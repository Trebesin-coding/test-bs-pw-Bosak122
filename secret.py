from playwright.sync_api import sync_playwright

URL = "https://souhrada.github.io/playwright-exam/"

USERNAME = "Jarmi"

PASSWORD = "Admin123"

with sync_playwright() as p: 
    browser = p.chromium.launch(headless = True)
    page = browser.new_page()

    page.goto(URL)

page.fill('input [name = "username"]', USERNAME)

page.fill('input [name = "password"]', PASSWORD)

page.click('button[type="submit"]')

page.wait_for_selector("#super-secret-text")

secret_message = page.inner_text("#select")

print("Tajná zpráva:", secret_message)

browser.close()
