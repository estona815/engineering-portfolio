"""Reproduce a Shiftleaf touch regression on two pinned snapshots. Built with OpenAI Codex."""
from hashlib import sha256
import os
from urllib.request import urlopen

from playwright.sync_api import sync_playwright

BEFORE = "6265e05b525886252f2c6f7f028fbb09ad2fb58c"
AFTER = "3186c37ecd53704fe41021b1f63b622af7ef64e2"


def snapshot(commit, digest):
    url = f"https://raw.githubusercontent.com/estona815/shiftleaf/{commit}/index.html"
    with urlopen(url, timeout=30) as response:
        source = response.read(500_000)
    if sha256(source).hexdigest() != digest:
        raise ValueError(f"Unverified snapshot {commit}")
    return source


def replay(browser, width, commit, source):
    context = browser.new_context(has_touch=True, is_mobile=True, service_workers="block",
                                  viewport={"width": width, "height": 700})
    url = "https://demo.invalid/index.html"
    context.route("**/*", lambda r: r.fulfill(body=source, content_type="text/html; charset=utf-8")
                  if r.request.url == url else r.abort())
    page = context.new_page()
    page.set_default_timeout(5000)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(url)
    page.evaluate("""() => {
        window.taps = []
        document.addEventListener('touchstart', e => taps.push(e.timeStamp), true)
    }""")
    button = page.locator("#next")
    button.scroll_into_view_if_needed()
    rect = button.bounding_box()
    # Do not re-locate the button after the first tap. Its center can move.
    for _ in range(2):
        page.touchscreen.tap(rect["x"] + rect["width"]/2, rect["y"] + rect["height"]/2)
    page.wait_for_timeout(400)
    times = page.evaluate("taps")
    assert len(times) == 2 and 0 <= times[1] - times[0] < 300, ("Retry timing", times)
    engine = browser.browser_type.name
    actual = page.inner_text("#step")
    print(engine, width, commit[:7], actual, flush=True)
    expected = "All checked." if commit == BEFORE and engine == "webkit" else "Leave by 09:25"
    assert actual == expected, "Behavior differs from recorded run. Check engine version."
    if commit == AFTER:
        assert page.evaluate("document.activeElement.id") == "step"
        button.tap()
        assert page.inner_text("#step") == "All checked."
        page.locator("#back").press("Enter")
        assert page.inner_text("#step") == "Leave by 09:25"
        page.locator("#back").press("Space")
        assert page.inner_text("#step") == "Find Library 104"
    assert not errors, errors


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    cases = {BEFORE: snapshot(BEFORE, "1a71ce0396f86d83988dee50c6453c9dc0a3a8d7c272d010087768a2850f3a4a"),
             AFTER: snapshot(AFTER, "74d145a10dc929ffa16d772925e8466abbaddfe9324ea4682e849faeaaaf2859")}
    with sync_playwright() as pw:
        for engine in [pw.chromium, pw.webkit]:
            path = os.getenv("PLAYWRIGHT_WEBKIT_PATH") if engine == pw.webkit else None
            browser = engine.launch(executable_path=path)
            try:
                print(engine.name, browser.version, flush=True)
                for width in [320, 390, 820]:
                    for commit, source in cases.items():
                        replay(browser, width, commit, source)
            finally:
                browser.close()


if __name__ == "__main__":
    main()
