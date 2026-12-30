from playwright.sync_api import Locator, Page

from config.settings import BASE_URL
from pages.base_page import BasePage


class DropdownPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.heading: Locator = page.get_by_role(
            "heading",
            name="Dropdown",
            exact=True,
        )
        self.country_select: Locator = page.get_by_label(
            "Select a country",
            exact=True,
        )
        self.country_result: Locator = (
            page.locator(".result")
            .filter(has_text="Selected country:")
            .locator("strong")
        )
        self.languages_select: Locator = page.get_by_label(
            "Languages you speak",
            exact=True,
        )
        self.languages_result: Locator = page.get_by_test_id(
            "languages-result"
        ).locator("strong")
        self.shirt_size_button: Locator = page.locator("#shirt-size-button")
        self.shirt_size_listbox: Locator = page.get_by_role(
            "listbox",
            name="Shirt size",
            exact=True,
        )
        self.shirt_size_result: Locator = page.get_by_test_id(
            "size-result"
        ).locator("strong")

    def open(self) -> None:
        self.navigate(f"{BASE_URL.rstrip('/')}/basic/dropdown")

    def get_shirt_size_option(self, size: str) -> Locator:
        return self.shirt_size_listbox.get_by_role(
            "option",
            name=size,
            exact=True,
        )
