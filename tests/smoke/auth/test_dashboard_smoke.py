import pytest


@pytest.mark.smoke
@pytest.mark.regression
def test_dashboard_smoke(login_setup):
    """
    Verify that dashboard loads successfully after login.
    """

    dashboard = login_setup   # ✅ Do NOT reinitialize

    dashboard.verify_dashboard_loaded()