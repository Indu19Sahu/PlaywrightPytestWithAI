from playwright.sync_api import Locator, Page

from config.settings import BASE_URL
from pages.base_page import BasePage


class RadioButtonsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.heading: Locator = page.get_by_role(
            "heading",
            name="Radio Buttons",
            exact=True,
        )
        self.selected_browser: Locator = page.locator(".result strong")

    def open(self) -> None:
        self.navigate(f"{BASE_URL.rstrip('/')}/basic/radio-buttons")

    def get_radio_button(self, name: str) -> Locator:
        return self.page.get_by_role("radio", name=name, exact=True)
