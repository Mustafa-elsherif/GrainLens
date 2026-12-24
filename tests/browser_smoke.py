"""Exercise the public build on desktop and mobile, without external services."""

import os
import shutil
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

from playwright.sync_api import sync_playwright


def exercise(page, width):
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.set_default_timeout(12000)
    page.goto(f"http://127.0.0.1:{http.server_port}/", wait_until="networkidle")
    page.locator("#lab").wait_for()
    assert page.locator("html").get_attribute("lang") == "en"
    assert page.locator("#lang").count() == 0
    assert page.locator(".field img").evaluate("x=>x.naturalWidth>0")
    assert "92.95%" in page.inner_text("#cards")
    page.locator("#scale").press("End")
    assert "34.55%" in page.inner_text("#cards")
    assert "78.96%" in page.inner_text("#cards")
    page.select_option("#filter", "review")
    page.set_input_files("#file", "web/example.csv")
    page.locator("#source").filter(has_text="Local").wait_for()
    assert "—" in page.inner_text("#cards")
    with page.expect_download() as event:
        page.click("#export")
    assert event.value.suggested_filename == "grainlens-review.json"
    page.set_input_files(
        "#file", dict(name="bad.csv", mimeType="text/csv", buffer=b"bad data")
    )
    page.locator("#warning").filter(has_text="Invalid").wait_for()
    page.click("#reset")
    assert "92.95%" in page.inner_text("#cards")
    assert page.evaluate("document.documentElement.scrollWidth") <= width
    assert not errors, errors
    if os.getenv("CAPTURE") and width == 1280:
        page.screenshot(path="docs/images/live.png", full_page=True)


if __name__ == "__main__":
    handler = partial(SimpleHTTPRequestHandler, directory="_site")
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as http:
        Thread(target=http.serve_forever, daemon=True).start()
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(
                    executable_path=os.getenv("CHROME_BIN")
                    or shutil.which("google-chrome")
                )
                for size in [(390, 844), (1280, 900)]:
                    tab = browser.new_page(
                        viewport=dict(zip(("width", "height"), size, strict=True))
                    )
                    exercise(tab, size[0])
                    print("Passed", size)
                    tab.close()
                browser.close()
        finally:
            http.shutdown()
