import json
from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.checkboxes_page import CheckboxesPage


PROJECT_ROOT = Path(__file__).resolve().parent.parent
TEST_DATA_PATH = PROJECT_ROOT / "test_data" / "test_data.json"

with TEST_DATA_PATH.open(encoding="utf-8") as test_data_file:
    TEST_DATA = json.load(test_data_file)["checkboxes"]


def test_checkboxes_start_unchecked(page):
    checkboxes_page = CheckboxesPage(page)
    checkboxes_page.open()

    expect(checkboxes_page.heading).to_be_visible()
    for checkbox, state in (
        (checkboxes_page.newsletter_checkbox, checkboxes_page.newsletter_state),
        (checkboxes_page.terms_checkbox, checkboxes_page.terms_state),
    ):
        expect(checkbox).to_be_visible()
        expect(checkbox).to_be_enabled()
        expect(checkbox).not_to_be_checked()
        expect(state).to_have_text(TEST_DATA["unchecked"])

        checkbox.uncheck()
        expect(checkbox).not_to_be_checked()
        expect(state).to_have_text(TEST_DATA["unchecked"])


@pytest.mark.parametrize("checkbox_name", ("newsletter", "terms"))
def test_checkbox_can_be_checked_and_unchecked(page, checkbox_name):
    checkboxes_page = CheckboxesPage(page)
    checkboxes_page.open()

    checkbox, state = {
        "newsletter": (
            checkboxes_page.newsletter_checkbox,
            checkboxes_page.newsletter_state,
        ),
        "terms": (
            checkboxes_page.terms_checkbox,
            checkboxes_page.terms_state,
        ),
    }[checkbox_name]

    checkbox.check()
    expect(checkbox).to_be_checked()
    expect(state).to_have_text(TEST_DATA["checked"])

    checkbox.uncheck()
    expect(checkbox).not_to_be_checked()
    expect(state).to_have_text(TEST_DATA["unchecked"])


def test_checkboxes_toggle_independently(page):
    checkboxes_page = CheckboxesPage(page)
    checkboxes_page.open()

    newsletter = checkboxes_page.newsletter_checkbox
    terms = checkboxes_page.terms_checkbox

    newsletter.check()
    terms.check()
    expect(newsletter).to_be_checked()
    expect(terms).to_be_checked()

    newsletter.uncheck()
    expect(newsletter).not_to_be_checked()
    expect(checkboxes_page.newsletter_state).to_have_text(TEST_DATA["unchecked"])
    expect(terms).to_be_checked()
    expect(checkboxes_page.terms_state).to_have_text(TEST_DATA["checked"])

    terms.uncheck()
    expect(terms).not_to_be_checked()
    expect(checkboxes_page.terms_state).to_have_text(TEST_DATA["unchecked"])
