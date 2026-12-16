"""Replay nine pinned Devpost QA cases in an isolated browser. Created with OpenAI Codex."""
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
    assert len({case["repo"] for case in cases}) == len(cases) == 9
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
