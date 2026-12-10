"""Fill in the access request form in a browser, as a person would. python submit_access.py <username> <access> <reason> [screenshot.png]"""
import sys
from playwright.sync_api import sync_playwright
user, access, reason = sys.argv[1:4]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1100, "height": 820}, device_scale_factor=1.5)
    pg.goto("http://localhost:5678/form/" + (sys.argv[5] if len(sys.argv) > 5 else "access-request")); pg.wait_for_selector("form")
    pg.get_by_label("Your username").fill(user)
    pg.get_by_label("Access").select_option(access)
    pg.get_by_label("Why do you need it?").fill(reason)
    if len(sys.argv) > 4 and sys.argv[4]: pg.screenshot(path=sys.argv[4])
    pg.get_by_role("button", name="Submit").click(); pg.wait_for_timeout(1500)
    print("form submitted:", pg.locator("body").inner_text()[:120].replace("\n", " "))
    b.close()
