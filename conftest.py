#TODO: Launch the browser using playwring python and yield the browser instance to the test functions.
# After the tests are done, close the browser.
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p


@pytest.fixture
def browser(playwright_instance):
    browser = playwright_instance.chromium.launch(
        headless=False
    )

    yield browser

    browser.close()


@pytest.fixture
def page(browser):
    page = browser.new_page()

    yield page

    page.close()