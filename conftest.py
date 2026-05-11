import pytest
from pages.auth.login_page import LoginPage
from utils.config_reader import get_config


@pytest.fixture(scope="function")
def login_setup(page):
    config = get_config()

    login_page = LoginPage(page)
    login_page.open()

    dashboard = login_page.login(
        config["USERNAME"],
        config["PASSWORD"]
    )

    return dashboard