from playwright.sync_api import Locator, Page

from config.settings import BASE_URL
from pages.base_page import BasePage


class CheckboxesPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.heading: Locator = page.get_by_role(
            "heading",
            name="Checkboxes",
            exact=True,
        )
        self.newsletter_checkbox: Locator = page.get_by_role(
            "checkbox",
            name="Subscribe to newsletter",
            exact=True,
        )
        self.terms_checkbox: Locator = page.get_by_role(
            "checkbox",
            name="Accept terms and conditions",
            exact=True,
        )
        self.newsletter_state: Locator = (
            page.locator("p")
            .filter(has_text="Newsletter:")
            .locator("strong")
        )
        self.terms_state: Locator = (
            page.locator("p")
            .filter(has_text="Terms:")
            .locator("strong")
        )

    def open(self) -> None:
        self.navigate(f"{BASE_URL.rstrip('/')}/basic/checkboxes")
