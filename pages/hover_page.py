from playwright.sync_api import Locator, Page

from config.settings import BASE_URL
from pages.base_page import BasePage


class HoverPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.heading: Locator = page.get_by_role(
            "heading",
            name="Hover",
            exact=True,
        )
        self.basic_hover_target: Locator = page.locator(".hover-box")
        self.basic_hover_state: Locator = (
            page.locator(".test-card")
            .filter(has_text="Basic hover")
            .locator(".result strong")
        )
        self.hover_menu_trigger: Locator = page.get_by_role(
            "button",
            name="Move mouse here",
            exact=True,
        )
        self.hover_menu_result: Locator = page.get_by_test_id(
            "hover-menu-result"
        ).locator("strong")
        self.tooltip_trigger: Locator = page.get_by_role(
            "button",
            name="Shipping info",
            exact=True,
        )
        self.tooltip: Locator = page.get_by_role("tooltip")

    def open(self) -> None:
        self.navigate(f"{BASE_URL.rstrip('/')}/basic/hover")

    def get_hover_menu_option(self, option: str) -> Locator:
        return self.page.get_by_role("button", name=option, exact=True)
