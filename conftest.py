import os
from datetime import datetime

import pytest
from utils.driver_factory import get_driver


@pytest.fixture
def driver():
    driver = get_driver()
    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        # Verifica si el test usa el fixture driver
        if "driver" in item.funcargs:

            driver = item.funcargs["driver"]

            screenshots_dir = "screenshots"

            os.makedirs(screenshots_dir, exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            screenshot_name = f"{item.name}_{timestamp}.png"

            screenshot_path = os.path.join(
                screenshots_dir,
                screenshot_name
            )

            driver.save_screenshot(screenshot_path)