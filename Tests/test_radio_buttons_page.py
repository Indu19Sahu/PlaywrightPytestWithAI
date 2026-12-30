import json
from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.radio_buttons_page import RadioButtonsPage


PROJECT_ROOT = Path(__file__).resolve().parent.parent
TEST_DATA_PATH = PROJECT_ROOT / "test_data" / "test_data.json"

with TEST_DATA_PATH.open(encoding="utf-8") as test_data_file:
    TEST_DATA = json.load(test_data_file)["radio_buttons"]


def test_radio_buttons_default_state(page):
    radio_buttons_page = RadioButtonsPage(page)
    radio_buttons_page.open()

    expect(radio_buttons_page.heading).to_be_visible()
    expect(radio_buttons_page.selected_browser).to_have_text(
        TEST_DATA["default_selection"]
    )

    for name in TEST_DATA["enabled"]:
        radio = radio_buttons_page.get_radio_button(name)
        expect(radio).to_be_visible()
        expect(radio).to_be_enabled()
        expect(radio).not_to_be_checked()

    for name in TEST_DATA["disabled"]:
        radio = radio_buttons_page.get_radio_button(name)
        expect(radio).to_be_visible()
        expect(radio).to_be_disabled()
        expect(radio).not_to_be_checked()


@pytest.mark.parametrize("radio_name", TEST_DATA["enabled"])
def test_enabled_radio_button_selection_updates_result(page, radio_name):
    radio_buttons_page = RadioButtonsPage(page)
    radio_buttons_page.open()

    radio = radio_buttons_page.get_radio_button(radio_name)
    radio.check()

    expect(radio).to_be_checked()
    expect(radio_buttons_page.selected_browser).to_have_text(radio_name)


def test_selecting_another_radio_button_deselects_previous_selection(page):
    radio_buttons_page = RadioButtonsPage(page)
    radio_buttons_page.open()

    chrome = radio_buttons_page.get_radio_button("Chrome")
    firefox = radio_buttons_page.get_radio_button("Firefox")

    chrome.check()
    expect(chrome).to_be_checked()
    expect(radio_buttons_page.selected_browser).to_have_text("Chrome")

    firefox.check()
    expect(firefox).to_be_checked()
    expect(chrome).not_to_be_checked()
    expect(radio_buttons_page.selected_browser).to_have_text("Firefox")


def test_disabled_radio_button_cannot_be_selected(page):
    radio_buttons_page = RadioButtonsPage(page)
    radio_buttons_page.open()

    internet_explorer = radio_buttons_page.get_radio_button("Internet Explorer")

    expect(internet_explorer).to_be_disabled()
    expect(internet_explorer).not_to_be_checked()
    expect(radio_buttons_page.selected_browser).to_have_text("none")
