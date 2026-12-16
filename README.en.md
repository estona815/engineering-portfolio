# Kwon Jun

### Junior Software QA and AI Workflow Automation

**I build tools that make errors reproducible and keep results connected to their sources.**

I study Mechatronics at Korea Polytechnics, Seoul Jeongsu Campus, with graduation expected in **February 2027**. My personal and school projects combine web prototypes, device simulation and AI-assisted implementation.

[한국어 포트폴리오](README.md) · [Resume in Korean](docs/RESUME_QA_KO.md) · [Project guide](docs/PROJECT_INDEX.md) · [Recognition and evidence](docs/ACHIEVEMENTS.md)

## Reproduce a clock defect

Entering `15.000000001` minutes in Shiftleaf produced `09:24.99999999900001` on the departure card. The [Playwright regression](scripts/shiftleaf_regression.py) fetches two pinned HTML files, checks their SHA-256 hashes and runs both offline. It checks field focus, recovery without losing progress and a departure on the previous day. [Setup and evidence](case-studies/devpost-qa.md#clock-replay). OpenAI Codex assisted with implementation, tests and documentation. All schedules are fictional.

## Run eleven browser checks

[Replay the eleven cases](scripts/demo_checks.py) with `python3 -B scripts/demo_checks.py --webkit` after installing Playwright and both browser engines. The script verifies pinned source files before loading them in isolated browser contexts. It checks 16 scenarios across 11 projects, including a skipped checklist step, an inconsistent saved report and a gap between feasible cooling rates. [Setup and expected results in Korean](case-studies/devpost-qa.md#demo-checks). OpenAI Codex assisted with the code, checks and documentation.

Try [Repeat Window](https://estona815.github.io/repeat-window/). Select **Pulse + Pad**, enable the 10 ms timing limit and save the WAV. The replay checks the downloaded stereo frames against the timing shown on screen. [Inspect the waveform experiment](https://github.com/estona815/repeat-window/blob/c4a128003e3308993e5d69be83d880b617d7851b/timing.py).

Try [MotifMargin](https://estona815.github.io/motifmargin/). Set the finished height to 150 cm and use **Edit roll** to enter 351.94 cm. All 21 sampled repeat lengths fit, yet the planner flags a 0.06 cm shortage between samples. [See the calculation](https://github.com/estona815/motifmargin/tree/97cd7ff488146e7947098bdbd6fd354e04a8ce17#a-repeat-between-measurements).

Add `--compare-live` to compare the 18 published files with the tested snapshots. A difference may reflect a later release. The browser checks always use the pinned files.

### Try a design reversal

Open [InkBridge](https://estona815.github.io/inkbridge/current.html) and select **Scratch 65 + 66**. Layout B (52, 53, 55) goes from retaining 47.2% of its current to 100%, while the alternative (52, 53, 66) drops from 99.2% to 48.7%. The model uses a fixed voltage and equal edge resistances. [Five additional checks](case-studies/devpost-qa.md#extensions) cover this reversal, cooling uncertainty, missing labels, fabric placement and audio test controls.

## Devpost sponsor awards

- [VisitWeave](https://devpost.com/software/visitweave) links each question for a medical appointment to the note behind it. [Open the app](https://estona815.github.io/visitweave-univabio-2026/) and trace a question back to its source. UnivaBio awarded **Tin Computer Growth Credits (TOP 100 PROJECTS)**.
- [SlipSort](https://devpost.com/software/slipsort) lets people check appointment details against the original notice before exporting a calendar entry. [Watch the demo](https://www.youtube.com/watch?v=VHm4uzvJTK4). DSH Hacks V2 awarded **Tin Computer Growth Plan** to up to 100 eligible teams.

Both awards offer service credits. Receipt is unconfirmed. [Award galleries and QA examples in Korean](case-studies/devpost-qa.md)

[Replay the SlipSort follow-up in Swift](case-studies/slipsort.md) with `swift scripts/slipsort.swift`. The script checks three decisions per synthetic text against [72 captured cases](evidence/slipsort.csv). Three false holds remain. All versions postdate judging.

## Featured recognition · Jeonju Mayor's Award

**최우수상 (Jeonju Mayor's Award)** in Jeonju City's **2026 Population Innovation Project Citizen Policy Proposal Competition**.

**J-Shift 90** connects retired skilled workers, local manufacturing and youth housing in a proposed 90-day skills-settlement program. The result was announced on **October 30, 2026**. This is a policy proposal award; implementation outcomes are outside the documented scope.

[Policy proposal case study in Korean](case-studies/j-shift-90.md) · [Official result and evidence](docs/ACHIEVEMENTS.md)

## Selected engineering work

| Project | What to inspect | Contribution and scope |
|---|---|---|
| 2026 AI Content Competition commemorating the Week for the Elimination of Violence Against Women · Sejong Women’s Emergency Hotline 1366 Center | **Selected entry (당선)** · November 25, 2026 individual notification; exact award tier unconfirmed |
| [Company Workbench](case-studies/company-workbench.md) | Defect/fix comparison with identical inputs; CSV reconciliation with conflicting duplicates held for review | Personal prototypes; problem selection, AI-assisted implementation and review, reproducibility documentation |
| [GlyphCheck](case-studies/glyphcheck.md) | OCR source/edit traceability; review reset after editing; previous corrections preserved on request failure | Solo project with Codex assistance in design, implementation, tests and documentation |
| [NUTRONICS](case-studies/nutronics.md) | Normal dispensing, jam and retry scenarios with state and event logs | Team graduation project; website, simulator, validation materials and presentation preparation |

The documented **November 3, 2026** checks recorded **112/112** Company Workbench engine and persistence-boundary tests and **13/13** GlyphCheck frontend-logic regression checks. See [validation scope](docs/VALIDATION.md) for exact commits, test environments and limits.

## Awards and selected works

| Competition | Recorded result |
|---|---|
| **International AI Awards 2026 · Best AI Art** | **Silver Prize (Silver Winner)** · The Weather Archive · Certificate issued November 21, 2026 |
| Jeonju 2026 Population Innovation Project | **최우수상 (Jeonju Mayor's Award)** · J-Shift 90 |
| 2026 Suseong Architecture and Landscape Visual Works International Competition | **Encouragement Award, General Division** · The Breathing Section |
| 2026 Lucasverse Fanfiction Contest | **First Place** · Authorized Driver |
| KORAIL Retail 2026 Public Idea Competition | **Award recipient**; the individual notice does not specify a prize tier |
| Korea Forest Welfare Institute, 10th-anniversary content competition | **Selected work (입선), poster/illustration category** · 숲 한 칸 |
| Sangmyung University Korean Language and Culture Center, 2026 slogan competition | **행운상 (Lucky Prize)** |

## Finalist selection and platform approval

- **Build Beyond Hackathon:** [FitShadow](https://devpost.com/software/fitshadow-tolerance-ghost-lab), **Top 20 Finalists**.
- **Apps in Toss:** **싸괄 version 20260703-3** and **대신 version 20260718-7** approved.
- Other review-stage selections and educational admission are documented with their exact status in [the evidence register](docs/ACHIEVEMENTS.md).

The case studies describe individual responsibilities, AI assistance, code references and validation boundaries. [Contribution and AI use](docs/EVIDENCE.md)

Updated **2026-12-16**. Historical test dates remain attached to their original results.
