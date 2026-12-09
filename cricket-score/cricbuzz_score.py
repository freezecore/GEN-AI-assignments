"""
Week 1 · Day 3 · Task 1 — Capture a live cricket score with Playwright.

Opens cricbuzz.com, waits for the match strip at the top of the page to
render, prints the first live match's score and saves score.png.

    python cricbuzz_score.py              # headed (watch it work)
    python cricbuzz_score.py --headless   # no browser window

Selectors (found with DevTools -> Inspect, tested with document.querySelector):
    .carousal-item a[href^='/live-cricket-scores/']   one match card in the top strip
    span.text-cbLive / text-cbComplete / text-cbPreview   the status line; its class
                                                          says live / finished / upcoming
"""

import sys

from playwright.sync_api import TimeoutError as PlaywrightTimeout
from playwright.sync_api import sync_playwright

URL = "https://www.cricbuzz.com/"
CARD = ".carousal-item a[href^='/live-cricket-scores/']"
LIVE_CARD = CARD + ":has(span.text-cbLive)"
DONE_CARD = CARD + ":has(span.text-cbComplete)"
WAIT_MS = 30_000  # upper limit, not a sleep: wait_for_selector returns as soon as the card appears
SCREENSHOT = "score.png"


def describe(card):
    """Turn one match card into printable lines: match, one line per team, status."""
    lines = [card.get_attribute("title").strip()]
    for row in card.locator("div.flex.flex-col.gap-3 > div").all():
        parts = [t.strip() for t in row.inner_text().splitlines() if t.strip()]
        lines.append(" ".join(parts))  # e.g. "IND 287-4 (45.2)", or just "IND" if yet to bat
    lines.append(card.locator("span[class*='text-cb']").last.inner_text().strip())
    return lines


def main():
    headless = "--headless" in sys.argv

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        page = browser.new_page(viewport={"width": 1366, "height": 768})
        page.goto(URL, wait_until="domcontentloaded")

        try:
            page.wait_for_selector(CARD, timeout=WAIT_MS)
        except PlaywrightTimeout:
            if "access denied" in page.title().lower():
                print("Cricbuzz refused this browser (Access Denied).")
            else:
                print(f"No match cards appeared within {WAIT_MS // 1000}s.")
            page.screenshot(path=SCREENSHOT)
            print(f"saved {SCREENSHOT} (shows what the page looked like)")
            browser.close()
            sys.exit(1)

        live = page.locator(LIVE_CARD)
        if live.count():
            card = live.first
        else:
            print("No match is live right now.")
            done = page.locator(DONE_CARD)
            if not done.count():
                browser.close()
                return
            print("Latest result instead:\n")
            card = done.first

        print("\n".join(describe(card)))
        card.scroll_into_view_if_needed()
        page.screenshot(path=SCREENSHOT)
        print(f"\nsaved {SCREENSHOT}")
        browser.close()


if __name__ == "__main__":
    main()
