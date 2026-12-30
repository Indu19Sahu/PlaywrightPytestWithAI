import json
from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.buttons_page import ButtonsPage


PROJECT_ROOT = Path(__file__).resolve().parent.parent
TEST_DATA_PATH = PROJECT_ROOT / "test_data" / "test_data.json"

with TEST_DATA_PATH.open(encoding="utf-8") as test_data_file:
    TEST_DATA = json.load(test_data_file)["buttons"]


@pytest.mark.parametrize(
    ("button_name", "expected_result"),
    TEST_DATA["click_results"].items(),
)
def test_basic_button_click_displays_result(page, button_name, expected_result):
    buttons_page = ButtonsPage(page)
    buttons_page.open()

    expect(buttons_page.heading).to_be_visible()
    button_locators = {
        "Click me": buttons_page.click_me_button,
        "Primary action": buttons_page.primary_action_button,
    }
    buttons_page.click_button(button_locators[button_name])

    expect(buttons_page.status_message).to_have_text(expected_result)


def test_buttons_have_expected_enabled_states(page):
    buttons_page = ButtonsPage(page)
    buttons_page.open()

    expect(buttons_page.heading).to_be_visible()
    for button in (
        buttons_page.click_me_button,
        buttons_page.primary_action_button,
        buttons_page.double_click_button,
        buttons_page.right_click_button,
    ):
        expect(button).to_be_visible()
        expect(button).to_be_enabled()

    expect(buttons_page.disabled_button).to_be_visible()
    expect(buttons_page.disabled_button).to_be_disabled()
    expect(buttons_page.status_message).to_have_count(0)


def test_disabled_button_is_not_enabled(page):
    buttons_page = ButtonsPage(page)
    buttons_page.open()

    expect(buttons_page.disabled_button).to_be_visible()
    expect(buttons_page.disabled_button).to_be_disabled()
    expect(buttons_page.status_message).to_have_count(0)


def test_double_click_button_ignores_single_click_and_handles_double_click(page):
    buttons_page = ButtonsPage(page)
    buttons_page.open()

    double_click = buttons_page.double_click_button
    buttons_page.click_button(double_click)
    expect(buttons_page.status_message).to_have_count(0)

    buttons_page.double_click(double_click)
    expect(buttons_page.status_message).to_have_text(
        TEST_DATA["double_click"]["result"]
    )


def test_right_click_button_ignores_left_click_and_handles_right_click(page):
    buttons_page = ButtonsPage(page)
    buttons_page.open()

    right_click = buttons_page.right_click_button
    buttons_page.click_button(right_click)
    expect(buttons_page.status_message).to_have_count(0)

    buttons_page.right_click(right_click)
    expect(buttons_page.status_message).to_have_text(
        TEST_DATA["right_click"]["result"]
    )
