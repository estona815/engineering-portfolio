"""Reproduce a Shiftleaf clock defect and check its fix on two pinned releases.

Run python3 -B scripts/shiftleaf_regression.py with Playwright and Chromium.
Pass --webkit to include WebKit. Only two public HTML files are fetched.
Each is verified before execution. All form data is synthetic.
"""
import argparse
import hashlib
from urllib.request import urlopen

from playwright.sync_api import sync_playwright

BEFORE = ("2ded2939e043699f91dd581fc4e9b4cc04c3d77c",
          "ce7f93aea001d9f2750416c8e7322b67589e184552998eee09acc20441ecc981")
AFTER = ("5594eec23e61107f1a30e9a35b429f6ef30f66db",
         "a182de38f666bc53340326c44f88a22eb066569e93530df5ca0c95abfa67fc86")


def fetch(release):
    commit, expected = release
    url = f"https://raw.githubusercontent.com/estona815/shiftleaf/{commit}/index.html"
    with urlopen(url, timeout=25) as response:
        contents = response.read(100_000)
    if hashlib.sha256(contents).hexdigest() != expected:
        raise ValueError(f"Unexpected source bytes for {commit}")
    return contents.decode("utf-8")


def check(condition, description):
    if not condition:
        raise AssertionError(description)


def replay(browser, html, fixed):
    page = browser.new_page(viewport={"width": 360, "height": 800})
    page.set_default_timeout(4000)
    page.context.set_offline(True)
    page.set_content(html)
    page.click("#next")
    page.click("#edit")
    minutes = page.locator('[name="travel"]')
    minutes.fill("15.000000001")
    page.click("#editor .primary")
    if not fixed:
        observed = page.inner_text("#step")
        print("Before", observed)
        check(observed.startswith("Leave by 09:24."), "Original defect did not reproduce")
        return

    page.wait_for_selector("#issues")
    note = page.inner_text("#required-travel")
    check("whole number" in note, "Missing field guidance")
    check(minutes.input_value() == "15.000000001", "Invalid draft was lost")
    page.click("#issueLinks button")
    check(minutes.evaluate("f => f === document.activeElement"), "Wrong field focused")
    minutes.fill("15.0")
    page.click("#editor .primary")
    check(page.inner_text("#step") == "Leave by 09:25", "Wrong time or lost route check")
    print("After", note, "→", page.inner_text("#step"))

    page.click("#edit")
    page.fill('[name="b0"]', "00:10")
    minutes.fill("25")
    page.click("#editor .primary")
    check("Leave by 23:45 the day before" in page.inner_text("#items"), "Midnight error")
    print("Midnight check passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--webkit", action="store_true")
    parser.add_argument("--webkit-path", help="Optional path to a locally installed WebKit launcher")
    args = parser.parse_args()
    before, after = fetch(BEFORE), fetch(AFTER)
    with sync_playwright() as pw:
        engines = [pw.chromium, pw.webkit] if args.webkit else [pw.chromium]
        for engine in engines:
            browser = engine.launch(executable_path=args.webkit_path if engine.name == "webkit" else None)
            try:
                print(engine.name, browser.version)
                replay(browser, before, False)
                replay(browser, after, True)
            finally:
                browser.close()


if __name__ == "__main__":
    main()
