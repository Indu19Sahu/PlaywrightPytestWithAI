from playwright.sync_api import Locator, Page

from config.settings import BASE_URL
from pages.base_page import BasePage


class InputsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.heading: Locator = page.get_by_role(
            "heading",
            name="Inputs",
            exact=True,
        )
        self.username_input: Locator = page.get_by_label("Username", exact=True)
        self.email_input: Locator = page.get_by_label("Email", exact=True)
        self.password_input: Locator = page.get_by_label("Password", exact=True)
        self.number_input: Locator = page.get_by_label("Number", exact=True)
        self.date_input: Locator = page.get_by_label("Date", exact=True)
        self.range_input: Locator = page.get_by_test_id("range-input")

        self.username_result: Locator = page.get_by_test_id(
            "username-result"
        ).locator("strong")
        self.email_result: Locator = page.get_by_test_id("result-email")
        self.password_result: Locator = page.get_by_test_id("result-password")
        self.number_result: Locator = page.get_by_test_id("result-number")
        self.date_result: Locator = page.get_by_test_id("result-date")
        self.range_result: Locator = page.get_by_test_id("result-range")

    def open(self) -> None:
        self.navigate(f"{BASE_URL.rstrip('/')}/basic/inputs")
