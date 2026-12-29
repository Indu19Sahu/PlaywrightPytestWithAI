from playwright.sync_api import Locator, Page

from config.settings import BASE_URL
from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.heading: Locator = page.get_by_role(
            "heading",
            name="Playwright practice: learn by testing a real app",
            level=1,
        )

    def open(self) -> None:
        self.navigate(BASE_URL)
