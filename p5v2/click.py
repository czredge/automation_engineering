"""Open a link in a browser, as the person reading the email would, and show what they see."""
import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    r = pg.goto(sys.argv[1]); pg.wait_for_timeout(800)
    print(r.status, pg.locator("body").inner_text()[:150].replace("\n", " ")); b.close()
