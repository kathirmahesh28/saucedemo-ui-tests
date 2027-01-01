import os
from pathlib import Path

import pytest
from selenium import webdriver

from pages.login_page import LoginPage
from pages.products_page import ProductsPage

SCREENSHOTS = Path(__file__).resolve().parent.parent / "screenshots"


@pytest.fixture
def driver():
    """Give each test its own clean browser. Set HEADED=1 to watch it run."""
    options = webdriver.ChromeOptions()
    if not os.getenv("HEADED"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,900")
    # Stop Chrome's "password found in a data breach" pop-up from covering the page.
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.fixture
def products(driver):
    """Log in and start each test on the products page."""
    LoginPage(driver).open().login("standard_user", "secret_sauce")
    page = ProductsPage(driver)
    assert page.title() == "Products"
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    """Save a screenshot when a test fails."""
    outcome = yield
    report = outcome.get_result()
    browser = item.funcargs.get("driver")
    if report.when == "call" and report.failed and browser:
        SCREENSHOTS.mkdir(exist_ok=True)
        browser.save_screenshot(str(SCREENSHOTS / f"{item.name}.png"))
