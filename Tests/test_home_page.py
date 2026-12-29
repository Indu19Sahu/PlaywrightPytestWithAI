from playwright.sync_api import expect

from pages.home_page import HomePage


def test_home_page_loads(page):
    home_page = HomePage(page)

    home_page.open()

    expect(page).to_have_title("QA Playground · Free Playwright Practice Exercises")
    expect(home_page.heading).to_be_visible()
