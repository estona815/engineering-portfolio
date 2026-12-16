// SlipSort synthetic text replay, developed with OpenAI Codex after judging.
import Foundation

public struct OCRLine: Codable, Identifiable, Sendable {
    public let id: Int
    public let text: String
    public let confidence: Float
    public let x: Double, y: Double, width: Double, height: Double
    public init(id: Int, text: String, confidence: Float = 1,
                x: Double = 0, y: Double = 0, width: Double = 1, height: Double = 0.1) {
        self.id = id; self.text = text; self.confidence = confidence
        self.x = x; self.y = y; self.width = width; self.height = height
    }
}

public struct FieldCandidate: Codable, Identifiable, Sendable {
    public let value: String
    public let lineID: Int
    public var id: String { "\(lineID)-\(value)" }
}

public struct Review: Codable, Sendable {
    public let dates: [FieldCandidate]
    public let times: [FieldCandidate]
    public let locations: [FieldCandidate]
    public let warnings: [String]
    public let uncertainLineIDs: [Int]
    public var dateNeedsReview: Bool {
        warnings.contains(Self.invalidDay) || warnings.contains(Self.mismatch)
    }
    static let invalidDay = "This date does not exist on the calendar. Review the original letter."
    static let mismatch = "The printed weekday and date disagree. Check the original letter before choosing a date."
    public var automaticChoiceSafe: Bool {
        Set(dates.map(\.value)).count == 1 && Set(times.map(\.value)).count == 1
        && locations.count == 1 && warnings.isEmpty
    }
}

public enum FieldExtractor {
    private static let months = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
    private static func captures(_ pattern: String, in text: String) -> [[String]] {
        guard let re = try? NSRegularExpression(pattern: pattern, options: .caseInsensitive) else { return [] }
        let range = NSRange(text.startIndex..<text.endIndex, in: text)
        return re.matches(in: text, range: range).map { match in
            (0..<match.numberOfRanges).map { i in
                guard let r = Range(match.range(at: i), in: text) else { return "" }
                return String(text[r])
            }
        }
    }
    public static func extract(_ lines: [OCRLine], revision: Int) -> Review {
        var dates: [FieldCandidate] = [], times: [FieldCandidate] = [], locations: [FieldCandidate] = []
        var warnings: [String] = []
        for line in lines {
            for m in captures(#"\b(20\d{2})-(\d{2})-(\d{2})\b"#, in: line.text) {
                dates.append(.init(value: "\(m[1])-\(m[2])-\(m[3])", lineID: line.id))
            }
            for m in captures(#"\b(\d{1,2})\s+(January|February|March|April|May|June|July|August|September|October|November|December)\s+(20\d{2})\b"#, in: line.text) {
                guard let mo = months.firstIndex(of: m[2].lowercased()), let day = Int(m[1]) else { continue }
                dates.append(.init(value: String(format: "%@-%02d-%02d", m[3], mo + 1, day), lineID: line.id))
            }
            for m in captures(#"\b(\d{1,2}):(\d{2})\s*(AM|PM)?\b"#, in: line.text) {
                guard var h = Int(m[1]), let minute = Int(m[2]), minute < 60 else { continue }
                if !m[3].isEmpty {
                    guard (1...12).contains(h) else { continue }
                    h = h % 12 + (m[3].uppercased() == "PM" ? 12 : 0)
                }
                guard h < 24 else { continue }
                times.append(.init(value: String(format: "%02d:%02d", h, minute), lineID: line.id))
            }
            let trimmed = line.text.trimmingCharacters(in: .whitespacesAndNewlines)
            for prefix in ["Location:", "Venue:"] where trimmed.lowercased().hasPrefix(prefix.lowercased()) {
                let value = String(trimmed.dropFirst(prefix.count)).trimmingCharacters(in: .whitespacesAndNewlines)
                if !value.isEmpty { locations.append(.init(value: value, lineID: line.id)) }
            }
            if !captures(#"\b(cancelled|canceled|changed|rescheduled|superseded|replaces)\b"#, in: line.text).isEmpty {
                warnings.append("This letter mentions a cancellation or changed booking. Check which appointment is current.")
            }
            if !captures(#"\b\d{1,2}/\d{1,2}/\d{2,4}\b"#, in: line.text).isEmpty {
                warnings.append("Numeric slash dates can be ambiguous. Enter the intended ISO date yourself.")
            }
        }
        // Check local civil dates independently of the device's current zone.
        // Accept a wrapped weekday only with a nearby, aligned date label.
        var calendar = Calendar(identifier: .gregorian)
        calendar.timeZone = TimeZone(secondsFromGMT: 0)!
        let weekdayKeys = ["sun", "mon", "tue", "wed", "thu", "fri", "sat"]
        let weekdayPattern = #"\b(sun(?:day)?|mon(?:day)?|tue(?:s(?:day)?)?|wed(?:nesday)?|thu(?:r(?:s(?:day)?)?)?|fri(?:day)?|sat(?:urday)?)\b"#
        for field in dates {
            let parts = field.value.split(separator: "-").compactMap { Int($0) }
            guard parts.count == 3,
                  let date = calendar.date(from: DateComponents(year: parts[0], month: parts[1], day: parts[2])),
                  calendar.component(.year, from: date) == parts[0],
                  calendar.component(.month, from: date) == parts[1],
                  calendar.component(.day, from: date) == parts[2] else {
                warnings.append(Review.invalidDay)
                continue
            }
            let expected = weekdayKeys[calendar.component(.weekday, from: date) - 1]
            guard let line = lines.first(where: { $0.id == field.lineID }) else { continue }
            var names = captures(weekdayPattern, in: line.text)
            if let i = lines.firstIndex(where: { $0.id == line.id }), i > 0 {
                let above = lines[i-1]
                let distance = above.y - line.y
                let heading = #"^\s*(?:appointment\s+)?date\s*:\s*"# + weekdayPattern + #"\.?\s*,?\s*$"#
                if abs(above.x-line.x) <= 0.04, distance > 0.015, distance <= 0.10,
                   !captures(#"^\s*(?:\d{1,2}\s+[a-z]+\s+20\d{2}|20\d{2}-\d{2}-\d{2})\s*$"#, in: line.text).isEmpty {
                    names += captures(heading, in: above.text)
                }
            }
            if names.contains(where: { $0[1].lowercased().prefix(3) != expected }) {
                warnings.append(Review.mismatch)
            }
        }
        // A single date can still belong to an inactive or provisional booking.
        // Join ordered OCR lines so a wrapped status remains visible.
        // Exempt only a complete, explicitly scoped parking sentence.
        // Other lines, including a second status about the visit, remain reviewable.
        let parking = #"^\s*(?:your|the)\s+parking\s+(?:pass|permit)\s+is\s+(?:no\s+longer\s+valid|on\s+hold|pending\s+confirmation)\.\s*$"#
        var statusLines: [String] = []
        let rawLines = lines.map(\.text)
        var pos = 0
        while pos < rawLines.count {
            let line = rawLines[pos]
            if !captures(parking, in: line).isEmpty {
                pos += 1
            } else if pos + 1 < rawLines.count &&
                        !captures(parking, in: line + " " + rawLines[pos + 1]).isEmpty {
                pos += 2
            } else {
                statusLines.append(line)
                pos += 1
            }
        }
        let wording = statusLines.joined(separator: " ")
        let reviewStatus = #"\b(?:postponed|deferred|withdrawn|tentative|provisional|unconfirmed|pending\s+confirmation|awaiting\s+confirmation|no\s+longer\s+valid|called\s+off|not\s+(?:yet\s+)?confirmed|on\s+hold)\b"#
        // A move or expiry must refer to the booking itself, not an office or pass.
        // Scope inactive wording to a booking noun, optionally followed by a label.
        // Do not consume arbitrary text between the subject and its status.
        let subject = #"\b(?:appointment|booking|visit|reservation)(?:\s+(?:time|date|slot|status))?(?:\s*[:–—-]\s*|\s+)"#
        let verb = #"(?:(?:is|was|has(?:\s+been)?)\s+)?(?:(?:now|still)\s+)?"#
        let baseline = #"\b(?:appointment|booking|visit)(?:\s+(?:time|date|slot))?\s+(?:(?:is|was|has(?:\s+been)?)\s+)?(?:now\s+)?(?:moved|void|expired|no\s+longer\s+(?:scheduled|active))\b"#
        let initial = #"(?:moved|shifted|void(?:ed)?|expired|no\s+longer\s+(?:booked|scheduled|active)|not\s+(?:yet\s+)?(?:booked|scheduled)|awaiting\s+(?:approval|review))\b"#
        let inactive = #"(?:moved|shifted|pushed\s+back|will\s+not\s+go\s+ahead|void(?:ed)?|expired|no\s+longer\s+(?:booked|scheduled|active)|not\s+(?:yet\s+)?(?:booked|scheduled)|awaiting\s+(?:approval|review))\b"#
        let bookingStatus = revision == 0 ? baseline : subject + verb + (revision == 1 ? initial : inactive)
        if !captures(reviewStatus, in: wording).isEmpty || !captures(bookingStatus, in: wording).isEmpty {
            warnings.append("This letter may describe a pending or inactive booking. Check its status before entering details.")
        }
        if Set(dates.map(\.value)).count != 1 { warnings.append("A single appointment date was not found. Choose it from the original letter.") }
        if Set(times.map(\.value)).count != 1 { warnings.append("A single appointment time was not found. Choose it from the original letter.") }
        if locations.count != 1 { warnings.append("A single labelled location was not found. Enter it from the original letter.") }
        let uncertain = lines.filter { $0.confidence < 0.8 }.map(\.id)
        if !uncertain.isEmpty { warnings.append("Some OCR lines have a low model confidence. Review the highlighted lines.") }
        return Review(dates: dates, times: times, locations: locations,
                      warnings: Array(Set(warnings)).sorted(), uncertainLineIDs: uncertain)
    }
}

// Same order as evidence/slipsort.csv. A suggestion still requires confirmation.
let phrases: [(String,String,Bool)] = [
    ("Booking status:", "Moved to another day.", false),
    ("Entrance status:", "Moved to another floor.", true),
    ("Appointment date:", "Moved by one week.", false),
    ("Parking desk:", "Moved by one floor.", true),
    ("Your reservation", "has been moved.", false),
    ("Your parking space", "has been moved.", true),
    ("This visit", "is no longer booked.", false),
    ("Your parking place", "is no longer booked.", true),
    ("Appointment status:", "Not scheduled.", false),
    ("Shuttle status:", "Not scheduled.", true),
    ("Your appointment", "is still awaiting approval.", false),
    ("Your parking pass", "is still awaiting approval.", true),
    ("Your booking", "was shifted to another day.", false),
    ("The main desk", "was shifted to another floor.", true),
    ("Your visit", "will not go ahead.", false),
    ("The welcome tour", "will not go ahead.", true),
    ("Visit status:", "Voided.", false),
    ("Guest ticket:", "Voided.", true),
    ("Your scheduled appointment", "has been pushed back.", false),
    ("The staff briefing", "has been pushed back.", true),
    ("Your reservation", "is no longer active.", false),
    ("Your visitor pass", "is no longer active.", true),
    ("Your booking", "has been put on hold.", false),
    ("The training session", "has been put on hold.", true),
]
let header = ["SLIPSORT / SYNTHETIC DEMO", "Appointment confirmed"]
let body = ["Date: 12 March 2030", "Time: 09:30 AM", "Location: Demo Room A"]
let footer = ["No patient record. Not a real booking.", "Created for testing. Not clinical advice."]
func label(_ value: Bool) -> String { value ? "suggest" : "hold" }
var results = ["case,expected,prior,first,second"]
var mismatches = [0,0,0]
for (i, (subject, status, expected)) in phrases.enumerated() {
    let note = subject + " " + status
    let layouts = [
        ("top", [note] + body),
        ("split", body + [subject, status]),
        ("insert", [body[0], body[1], note, body[2]])
    ]
    for (position, content) in layouts {
        let id = String(format: "p%02d_", i) + position
        let lines = (header + content + footer).enumerated().map {
            OCRLine(id: $0.offset, text: $0.element)
        }
        var row = [id, label(expected)]
        for revision in 0...2 {
            let result = FieldExtractor.extract(lines, revision: revision)
            if result.automaticChoiceSafe != expected { mismatches[revision] += 1 }
            row.append(label(result.automaticChoiceSafe))
        }
        results.append(row.joined(separator: ","))
    }
}
let evidence = URL(fileURLWithPath: #filePath).deletingLastPathComponent()
    .deletingLastPathComponent().appendingPathComponent("evidence/slipsort.csv")
let observed = try String(contentsOf: evidence, encoding: .utf8)
    .split(whereSeparator: { $0.isNewline }).map(String.init)
guard observed == results && results.count == 73 else {
    for (left,right) in zip(observed,results) where left != right {
        print("Recorded",left,"Replayed",right)
    }
    print("Mismatch with recorded Vision cases")
    exit(1)
}
print("72 text cases matched all three recorded decision columns.")
print("Decisions differing from fixture labels (prior, first, second)",mismatches)
for row in results.dropFirst() {
    let fields = row.split(separator: ",")
    if fields[1] != fields[4] { print("Remaining mismatch", row) }
}
