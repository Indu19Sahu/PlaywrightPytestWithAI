import json
from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.hover_page import HoverPage


PROJECT_ROOT = Path(__file__).resolve().parent.parent
TEST_DATA_PATH = PROJECT_ROOT / "test_data" / "test_data.json"

with TEST_DATA_PATH.open(encoding="utf-8") as test_data_file:
    TEST_DATA = json.load(test_data_file)["hover"]


def test_basic_hover_activates_and_resets_when_pointer_leaves(page):
    hover_page = HoverPage(page)
    hover_page.open()

    expect(hover_page.heading).to_be_visible()
    expect(hover_page.basic_hover_target).to_have_text(
        TEST_DATA["target_default_text"]
    )
    expect(hover_page.basic_hover_state).to_have_text(TEST_DATA["inactive"])

    hover_page.basic_hover_target.hover()
    expect(hover_page.basic_hover_target).to_have_text(
        TEST_DATA["target_hover_text"]
    )
    expect(hover_page.basic_hover_state).to_have_text(TEST_DATA["active"])

    hover_page.heading.hover()
    expect(hover_page.basic_hover_target).to_have_text(
        TEST_DATA["target_default_text"]
    )
    expect(hover_page.basic_hover_state).to_have_text(TEST_DATA["inactive"])


@pytest.mark.parametrize("option", TEST_DATA["menu_options"])
def test_hover_menu_shows_options_and_records_selection(page, option):
    hover_page = HoverPage(page)
    hover_page.open()

    expect(hover_page.hover_menu_result).to_have_text(TEST_DATA["menu_default"])
    for menu_option in TEST_DATA["menu_options"]:
        expect(hover_page.get_hover_menu_option(menu_option)).to_be_hidden()

    hover_page.hover_menu_trigger.hover()
    for menu_option in TEST_DATA["menu_options"]:
        expect(hover_page.get_hover_menu_option(menu_option)).to_be_visible()

    hover_page.get_hover_menu_option(option).click()
    expect(hover_page.hover_menu_result).to_have_text(option)

    hover_page.heading.hover()
    for menu_option in TEST_DATA["menu_options"]:
        expect(hover_page.get_hover_menu_option(menu_option)).to_be_hidden()
    expect(hover_page.hover_menu_result).to_have_text(option)


def test_tooltip_appears_on_hover_and_hides_when_pointer_leaves(page):
    hover_page = HoverPage(page)
    hover_page.open()

    expect(hover_page.tooltip).to_be_hidden()

    hover_page.tooltip_trigger.hover()
    expect(hover_page.tooltip).to_be_visible()
    expect(hover_page.tooltip).to_have_text(TEST_DATA["tooltip"])

    hover_page.heading.hover()
    expect(hover_page.tooltip).to_be_hidden()
