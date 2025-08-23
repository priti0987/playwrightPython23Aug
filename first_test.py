import time
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("http://whatsmyuseragent.org/")
    time.sleep(5)   
    print("title.....",page.title())
    page.screenshot(path="example.png")

    browser.close()