from pathlib import Path

import pytest


PROJECT_ROOT = Path(__file__).resolve().parent
REPORTS_DIR = PROJECT_ROOT / "Reports"


@pytest.fixture(scope="session", autouse=True)
def prepare_reports_directory():
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.failed:
        page = getattr(item, "funcargs", {}).get("page")
        if page:
            screenshot = REPORTS_DIR / f"{item.name}.png"
            page.screenshot(path=str(screenshot), full_page=True)
