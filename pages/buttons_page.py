from playwright.sync_api import Locator, Page, expect

from config.settings import BASE_URL
from pages.base_page import BasePage


class ButtonsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.heading: Locator = page.get_by_role(
            "heading",
            name="Buttons",
            exact=True,
        )
        self.click_me_button: Locator = page.get_by_role(
            "button",
            name="Click me",
            exact=True,
        )
        self.primary_action_button: Locator = page.get_by_role(
            "button",
            name="Primary action",
            exact=True,
        )
        self.disabled_button: Locator = page.get_by_role(
            "button",
            name="Disabled button",
            exact=True,
        )
        self.double_click_button: Locator = page.get_by_role(
            "button",
            name="Double click me",
            exact=True,
        )
        self.right_click_button: Locator = page.get_by_role(
            "button",
            name="Right click me",
            exact=True,
        )
        self.status_message: Locator = page.get_by_role("status")

    def open(self) -> None:
        self.navigate(f"{BASE_URL.rstrip('/')}/basic/buttons")

    def ensure_button_visible(self, button: Locator) -> None:
        button.scroll_into_view_if_needed()
        expect(button).to_be_visible()

    def click_button(self, button: Locator) -> None:
        self.ensure_button_visible(button)
        button.click()

    def double_click(self, button: Locator) -> None:
        self.ensure_button_visible(button)
        button.dblclick()

    def right_click(self, button: Locator) -> None:
        self.ensure_button_visible(button)
        button.click(button="right")
