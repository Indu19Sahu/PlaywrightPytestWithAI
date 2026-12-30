import json
from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.inputs_page import InputsPage


PROJECT_ROOT = Path(__file__).resolve().parent.parent
TEST_DATA_PATH = PROJECT_ROOT / "test_data" / "test_data.json"

with TEST_DATA_PATH.open(encoding="utf-8") as test_data_file:
    TEST_DATA = json.load(test_data_file)["inputs"]


def test_inputs_default_state(page):
    inputs_page = InputsPage(page)
    inputs_page.open()

    expect(inputs_page.heading).to_be_visible()
    expect(inputs_page.username_input).to_have_value(
        TEST_DATA["default_state"]["username"]
    )
    expect(inputs_page.username_result).to_have_text(
        TEST_DATA["default_state"]["username_result"]
    )

    for locator, result_key in (
        (inputs_page.email_result, "email_result"),
        (inputs_page.password_result, "password_result"),
        (inputs_page.number_result, "number_result"),
        (inputs_page.date_result, "date_result"),
    ):
        expect(locator).to_have_text(TEST_DATA["default_state"][result_key])

    expect(inputs_page.range_input).to_have_value(
        TEST_DATA["default_state"]["range"]
    )
    expect(inputs_page.range_result).to_have_text(
        TEST_DATA["default_state"]["range"]
    )


def test_valid_input_values_update_live_results(page):
    inputs_page = InputsPage(page)
    inputs_page.open()
    values = TEST_DATA["valid_values"]

    inputs_page.username_input.fill(values["username"])
    inputs_page.email_input.fill(values["email"])
    inputs_page.password_input.fill(values["password"])
    inputs_page.number_input.fill(values["number"])
    inputs_page.date_input.fill(values["date"])
    inputs_page.range_input.press("End")

    expect(inputs_page.username_result).to_have_text(values["username"])
    expect(inputs_page.email_result).to_have_text(values["email"])
    expect(inputs_page.password_result).to_have_text(
        TEST_DATA["valid_results"]["password"]
    )
    expect(inputs_page.number_result).to_have_text(values["number"])
    expect(inputs_page.date_result).to_have_text(values["date"])
    expect(inputs_page.range_result).to_have_text(
        TEST_DATA["valid_results"]["range"]
    )


def test_invalid_email_is_flagged_by_native_validation(page):
    inputs_page = InputsPage(page)
    inputs_page.open()
    invalid_email = TEST_DATA["invalid_email"]

    inputs_page.email_input.fill(invalid_email)

    expect(inputs_page.email_input).to_have_value(invalid_email)
    expect(inputs_page.email_result).to_have_text(invalid_email)
    assert inputs_page.email_input.evaluate(
        "(element) => element.validity.typeMismatch"
    )


@pytest.mark.parametrize(
    ("value", "validity_property"),
    [
        (item["value"], item["validity_property"])
        for item in TEST_DATA["out_of_range_numbers"]
    ],
)
def test_out_of_range_number_is_flagged_by_native_validation(
    page,
    value,
    validity_property,
):
    inputs_page = InputsPage(page)
    inputs_page.open()

    inputs_page.number_input.fill(value)

    expect(inputs_page.number_input).to_have_value(value)
    expect(inputs_page.number_result).to_have_text(value)
    assert inputs_page.number_input.evaluate(
        "(element, property) => element.validity[property]",
        validity_property,
    )
