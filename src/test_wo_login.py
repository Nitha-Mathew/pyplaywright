from playwright.sync_api import expect,sync_playwright

def test_vwo_login():
    browser=sync_playwright().start().chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://app.vwo.com/#/login")
    expect(page).to_have_title("Login - VWO")