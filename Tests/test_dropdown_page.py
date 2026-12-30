import json
from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.dropdown_page import DropdownPage


PROJECT_ROOT = Path(__file__).resolve().parent.parent
TEST_DATA_PATH = PROJECT_ROOT / "test_data" / "test_data.json"

with TEST_DATA_PATH.open(encoding="utf-8") as test_data_file:
    TEST_DATA = json.load(test_data_file)["dropdowns"]


def test_dropdowns_start_without_a_selection(page):
    dropdown_page = DropdownPage(page)
    dropdown_page.open()

    expect(dropdown_page.heading).to_be_visible()
    expect(dropdown_page.country_select).to_have_value("")
    expect(dropdown_page.country_result).to_have_text(TEST_DATA["none"])
    expect(dropdown_page.languages_select).to_have_values([])
    expect(dropdown_page.languages_result).to_have_text(TEST_DATA["none"])
    expect(dropdown_page.shirt_size_button).to_have_attribute(
        "aria-expanded",
        "false",
    )
    expect(dropdown_page.shirt_size_button).to_contain_text(
        TEST_DATA["initial_shirt_size"]
    )
    expect(dropdown_page.shirt_size_result).to_have_text(TEST_DATA["none"])
    expect(dropdown_page.shirt_size_listbox).to_be_hidden()


@pytest.mark.parametrize("country_name", TEST_DATA["countries"])
def test_country_select_updates_selected_country(page, country_name):
    dropdown_page = DropdownPage(page)
    dropdown_page.open()

    dropdown_page.country_select.select_option(label=country_name)

    expect(dropdown_page.country_select).to_have_value(country_name)
    expect(dropdown_page.country_result).to_have_text(country_name)


def test_country_can_be_reset_to_no_selection(page):
    dropdown_page = DropdownPage(page)
    dropdown_page.open()

    dropdown_page.country_select.select_option(label=TEST_DATA["countries"][0])
    dropdown_page.country_select.select_option(
        label=TEST_DATA["initial_country_option"]
    )

    expect(dropdown_page.country_select).to_have_value("")
    expect(dropdown_page.country_result).to_have_text(TEST_DATA["none"])


def test_languages_select_supports_multiple_selections_and_clearing(page):
    dropdown_page = DropdownPage(page)
    dropdown_page.open()
    selected_languages = TEST_DATA["selected_languages"]

    dropdown_page.languages_select.select_option(selected_languages)

    expect(dropdown_page.languages_select).to_have_values(selected_languages)
    expect(dropdown_page.languages_result).to_have_text(
        ", ".join(selected_languages)
    )

    dropdown_page.languages_select.select_option([])
    expect(dropdown_page.languages_select).to_have_values([])
    expect(dropdown_page.languages_result).to_have_text(TEST_DATA["none"])


@pytest.mark.parametrize("shirt_size", TEST_DATA["shirt_sizes"])
def test_custom_shirt_size_dropdown_selects_option(page, shirt_size):
    dropdown_page = DropdownPage(page)
    dropdown_page.open()

    dropdown_page.shirt_size_button.click()
    expect(dropdown_page.shirt_size_listbox).to_be_visible()
    expect(dropdown_page.shirt_size_button).to_have_attribute(
        "aria-expanded",
        "true",
    )
    dropdown_page.get_shirt_size_option(shirt_size).click()

    expect(dropdown_page.shirt_size_result).to_have_text(shirt_size)
    expect(dropdown_page.shirt_size_button).to_contain_text(shirt_size)
    expect(dropdown_page.shirt_size_button).to_have_attribute(
        "aria-expanded",
        "false",
    )
    expect(dropdown_page.shirt_size_listbox).to_be_hidden()


def test_escape_closes_shirt_size_menu_without_selecting(page):
    dropdown_page = DropdownPage(page)
    dropdown_page.open()

    dropdown_page.shirt_size_button.click()
    expect(dropdown_page.shirt_size_listbox).to_be_visible()
    page.keyboard.press("Escape")

    expect(dropdown_page.shirt_size_button).to_have_attribute(
        "aria-expanded",
        "false",
    )
    expect(dropdown_page.shirt_size_listbox).to_be_hidden()
    expect(dropdown_page.shirt_size_button).to_contain_text(
        TEST_DATA["initial_shirt_size"]
    )
    expect(dropdown_page.shirt_size_result).to_have_text(TEST_DATA["none"])
