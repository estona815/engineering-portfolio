"""Replay eleven pinned Devpost QA cases in an isolated browser. Created with OpenAI Codex."""
import argparse
import hashlib
import json
import os
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

ORIGIN = "https://demo.invalid/"


def verified_assets(case):
    assets = {}
    for name, digest in case["files"].items():
        url = f"https://raw.githubusercontent.com/estona815/{case['repo']}/{case['commit']}/{name}"
        with urlopen(url, timeout=30) as response:
            data = response.read(500_000)
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f"Unexpected file contents at {url}")
        assets[name] = data
    return assets


def check(page, repo):
    if repo == "shiftleaf":
        page.locator("#next").dblclick()
        assert page.inner_text("#step") == "Leave by 09:25"
        assert page.evaluate("document.activeElement.id") == "step"
    elif repo == "queuecast":
        assert page.is_visible("#policies")
        rows = page.locator("#policyRows tr").evaluate_all(
            "rows=>rows.map(r=>Array.from(r.cells,c=>c.textContent))")
        assert rows[0][-1] == "1,644 fewer" and rows[2][-1] == "452 more"
        assert rows[2][1] == "13 fewer"
    elif repo == "inkbridge":
        page.wait_for_selector("#regrets tr")
        assert "41, 53, 55" in page.inner_text("#robust")
        page.select_option("#interval", "0,25")
        assert "52, 53, 55" in page.inner_text("#robust")
        assert "0.1972" in page.inner_text("#robust")
    elif repo == "pairprobe-constructed-2026":
        text = page.inner_text("#fixedResult")
        assert "Place value or Reverse digits" in text
        assert "First 8 · Place value · 1 missing" in text
        page.locator("#fixedGrid select").nth(2).select_option("0")
        assert "differs on card 3" not in page.inner_text("#fixedResult")
        assert "Place value agrees with every recorded answer" in page.inner_text("#fixedResult")
    elif repo == "decaybench":
        for rate, outcome in [(7353, "30 °C room"), (7355, "No matching"), (7358, "29 °C room")]:
            page.click(f'[data-value="{rate}"]')
            assert outcome in page.inner_text("#answer")
        page.click('[data-value="16"]')
        assert "No matching" in page.inner_text("#answer")
    elif repo == "pinmirror":
        page.click("#own")
        page.fill("#sketch", "213456")
        page.get_by_text("Front", exact=True).last.click()
        page.get_by_text("Check a saved comparison", exact=True).click()
        page.click("#keepCurrent")
        report = page.input_value("#saved")
        assert "Differences: 2" in report
        page.fill("#saved", report.replace("Differences: 2", "Differences: 0"))
        assert "internally inconsistent" in page.inner_text("#compareNote")
    elif repo == "motifmargin":
        if not page.is_visible("#height"):
            page.click("#measure summary")
        page.fill("#height", "150")
        page.fill("#repeat", "32")
        page.click("#check-roll")
        page.fill("#available", "351.94")
        text = page.inner_text("#repeat-check")
        assert "All sampled values fit." in text
        assert "Short by 0.06 cm for full coverage." in text
        page.fill("#available", "352")
        assert "Range covered." in page.inner_text("#repeat-check")
        page.fill("#available", "340")
        assert "149.5 cm per panel" in page.inner_text("#repeat-check")
        page.fill("#height", "149.5")
        assert "Range covered." in page.inner_text("#repeat-check")
        page.fill("#height", "149.51")
        assert "Short by 10.93 cm for full coverage" in page.inner_text("#repeat-check")
    elif repo == "repeat-window":
        page.select_option("#clip", "mix")
        for drift, limit, frames, message in [
            (False, False, 19184, "42.67 ms early"),
            (True, False, 19197, "8.00 ms early"),
            (True, True, 19200, "Original timing kept"),
        ]:
            page.set_checked("#drift", drift)
            page.set_checked("#limit", limit)
            assert message in page.inner_text("#impact")
            with page.expect_download() as download:
                page.click("#save-loop")
            wav = download.value.path().read_bytes()
            assert wav[:4] == b"RIFF" and wav[8:12] == b"WAVE"
            assert int.from_bytes(wav[22:24], "little") == 2
            assert int.from_bytes(wav[24:28], "little") == 24000
            assert int.from_bytes(wav[32:34], "little") == 8
            assert wav[50:54] == b"data"
            assert int.from_bytes(wav[54:58], "little") == len(wav) - 58 == frames * 8
    elif repo == "facade-ray":
        page.click('[data-case="2"]')
        page.fill("#screenHeight", "3.90")
        page.click("#walk summary")
        page.click("#traceFar")
        assert page.input_value("#distance") == "12"
        assert page.get_attribute("#outcome", "data-state") == "reaches_eye"
        page.fill("#angle", "19.29005")
        assert page.get_attribute("#outcome", "data-state") == "misses_glazing"
        page.click("#traceFar")
        page.click("#walkApply")
        assert page.get_attribute("#outcome", "data-state") == "blocked_outgoing"
        page.click("#restoreNear")
        assert page.input_value("#distance") == "8"
        assert page.input_value("#screenHeight") == "4.60"
    elif repo == "pulse-interval-lab":
        def vote(fired, total):
            assert page.inner_text("#count") == f"{fired} of {total} fire"
            assert page.locator("#dots circle").count() == fired
            assert page.locator("#dots rect").count() == total - fired
            assert page.inner_text("#area") == "45.07%"
        vote(9, 15)
        page.click("#example")
        vote(4, 10)
        page.click("#reset")
        vote(9, 15)
    elif repo == "cratefair-genhacks-2026":
        slips = page.inner_text("#boxes")
        assert "Alder" in slips
        if not page.is_visible("#goalShare"):
            page.click("#appeal > summary")
        page.select_option("#goalShare", "67/100")
        page.select_option("#offerLang", "es")
        page.select_option("#offerLevel", "4")
        page.click("#batch > summary")
        for count, moves in [(1, 1), (2, 3)]:
            page.select_option("#acceptCount", str(count))
            text = page.inner_text("#boxPlan")
            assert f"Accept {count} · Minimum packed copies to move: {moves}." in text
        assert "Little Comet" in text and page.inner_text("#boxes") == slips
        page.select_option("#goalShare", "9/10")
        page.select_option("#offerLang", "en")
        page.select_option("#offerLevel", "1")
        page.select_option("#acceptCount", "2")
        text = page.inner_text("#boxPlan")
        assert "move: 0." in text and "Alder · 3 → 4 of 5" in text
        assert "Birch · 2 → 3 of 3" in text and page.inner_text("#boxes") == slips
    else:
        raise ValueError(repo)


def check_extension(page, repo):
    if repo == "inkbridge":
        for button, retained in [("#left", ["47.2%", "99.2%"]), ("#right", ["100.0%", "48.7%"])]:
            if button == "#right":
                page.click(button)
            assert page.get_attribute(button, "aria-pressed") == "true"
            cards = page.locator("article").filter(has=page.locator(".big"))
            assert cards.count() == 2
            for i, label in enumerate(["B · 52, 53, 55", "Alternative · 52, 53, 66"]):
                assert cards.nth(i).locator("h2").inner_text() == label
                assert cards.nth(i).locator(".big").inner_text() == retained[i]
    elif repo == "decaybench":
        assert page.inner_text("#width") == "8.987 pp"
        page.click('[data-t="20"]')
        assert page.inner_text("#width") == "8.836 pp"
    elif repo == "pinmirror":
        assert page.inner_text(".best") == "B2 · 2"
        page.get_by_text("6 → 6", exact=True).click()
        assert "count is fixed" in page.inner_text("#status")
        assert page.input_value("#B2") == "6"
    elif repo == "motifmargin":
        assert "346.76" in page.inner_text("#end")
        page.click("#fix")
        assert page.input_value("#depth") == "876"
        assert "320.00" in page.inner_text("#end")
    elif repo == "repeat-window":
        page.check("[value=limited]")
        page.click("#begin")
        page.evaluate("gain.gain.value = 0")
        assert page.evaluate("lengths[1]") == 19197
        page.click("#a")
        page.click("#stop")
        assert page.is_disabled("#xa") and page.is_disabled("#xb")
        assert page.evaluate("heard.size === 0")
    else:
        raise ValueError(repo)


def run(browser, case, assets):
    mime = {".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".svg": "image/svg+xml"}
    errors = []

    def serve(route):
        url = route.request.url
        name = urlsplit(url).path.lstrip("/")
        if url.startswith(ORIGIN) and name in assets:
            route.fulfill(body=assets[name], content_type=mime[Path(name).suffix]+"; charset=utf-8")
        else:
            errors.append("Blocked unexpected request: " + url)
            route.abort()

    context = browser.new_context(service_workers="block", viewport={"width": 1200, "height": 860})
    context.route("**/*", serve)
    page = context.new_page()
    page.set_default_timeout(6000)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(ORIGIN + case["entry"])
    check(page, case["repo"])
    if "extension" in case:
        page.goto(ORIGIN + case["extension"])
        check_extension(page, case["repo"])
    assert not errors, errors
    print(browser.browser_type.name, case["repo"], "PASS")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to keep all checks enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--webkit", action="store_true", help="Also check WebKit")
    parser.add_argument("--compare-live", action="store_true",
                        help="Also compare current GitHub Pages files with the pinned bytes")
    args = parser.parse_args()
    cases = json.loads(Path(__file__).with_name("demo_assets.json").read_text(encoding="utf-8"))
    assert len({case["repo"] for case in cases}) == len(cases) == 11
    snapshots = [(case, verified_assets(case)) for case in cases]
    differences = []
    if args.compare_live:
        for case, assets in snapshots:
            for name, pinned in assets.items():
                url = f"https://estona815.github.io/{case['repo']}/{name}"
                with urlopen(url, timeout=30) as response:
                    if response.read(len(pinned) + 1) != pinned:
                        differences.append(url)
        print(sum(len(files) for _, files in snapshots), "live files compared")
    with sync_playwright() as pw:
        for engine in ([pw.chromium, pw.webkit] if args.webkit else [pw.chromium]):
            browser = engine.launch(executable_path=os.getenv("PLAYWRIGHT_WEBKIT_PATH") if engine == pw.webkit else None)
            try:
                for case, assets in snapshots:
                    run(browser, case, assets)
            finally:
                browser.close()
    if differences:
        raise SystemExit("Live files differ from pinned versions:\n" + "\n".join(differences))


if __name__ == "__main__":
    main()
