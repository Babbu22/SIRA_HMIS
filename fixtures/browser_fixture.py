import pytest
from playwright.sync_api import sync_playwright
from utils.config_reader import get_config

@pytest.fixture(scope="session")
def browser():
    config = get_config()

    with sync_playwright() as p:
        browser = getattr(p, config["BROWSER"]).launch(
            headless=config["HEADLESS"]
        )
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()
