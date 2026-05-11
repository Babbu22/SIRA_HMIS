import pytest
from pages.auth.login_page import LoginPage
from utils.config_reader import get_config

@pytest.fixture(scope="function")
def login(pages):
    config = get_config()
    login_page = LoginPage(pages)
    login_page.open()
    login_page.login(config["USERNAME"], config["PASSWORD"])
    return pages
