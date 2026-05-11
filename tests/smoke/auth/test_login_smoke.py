import pytest
from pages.auth.login_page import LoginPage
from utils.config_reader import get_config


@pytest.mark.smoke
@pytest.mark.regression
def test_login_smoke(page):

    config = get_config()
    login_page = LoginPage(page)

    # Optional isolation for safety
    page.context.clear_cookies()

    # Step 1: Open login page
    login_page.open()

    # Step 2: Perform login
    dashboard_page = login_page.login(
        config["USERNAME"],
        config["PASSWORD"]
    )

    # Step 3: Validate dashboard loaded
    dashboard_page.verify_dashboard_loaded()