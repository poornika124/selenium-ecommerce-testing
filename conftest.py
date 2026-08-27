"""
Shared PyTest fixtures for the test suite.

Run examples:
    pytest                                  # Chrome, headed
    pytest --browser=firefox                # Firefox, headed
    pytest --browser=chrome --headless      # Chrome, headless (e.g. CI)
"""

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from utils.config import IMPLICIT_WAIT_SECONDS


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome",
                      help="Browser to run tests in: chrome or firefox")
    parser.addoption("--headless", action="store_true", default=False,
                      help="Run browser in headless mode")


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser").lower()
    headless = request.config.getoption("--headless")

    if browser == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        drv = webdriver.Firefox(options=options)
    else:
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1400,1000")
        options.add_argument("--no-sandbox")
        drv = webdriver.Chrome(options=options)

    drv.implicitly_wait(IMPLICIT_WAIT_SECONDS)
    yield drv
    drv.quit()


@pytest.fixture
def logged_in_driver(driver):
    """A driver instance that's already logged in as the standard user."""
    from pages.login_page import LoginPage
    from utils.config import VALID_USER

    login_page = LoginPage(driver)
    login_page.load()
    login_page.login(VALID_USER["username"], VALID_USER["password"])
    return driver


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach a screenshot to failed tests (saved under reports/screenshots)."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver") or item.funcargs.get("logged_in_driver")
        if driver is not None:
            import os
            os.makedirs("reports/screenshots", exist_ok=True)
            safe_name = item.name.replace("/", "_")
            driver.save_screenshot(f"reports/screenshots/{safe_name}.png")
