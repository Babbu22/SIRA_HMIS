import pytest
# import inspect

@pytest.mark.smoke
def test_logout_smoke(login_setup):

    

    # print("TYPE:", type(login_setup))
    # print("FILE:", inspect.getfile(login_setup.__class__))
    # print("METHODS:", dir(login_setup))
    """
    Verify that user can logout successfully.
    """

    dashboard = login_setup   # fixture already returns DashboardPage

    # Ensure dashboard loaded
    dashboard.verify_dashboard_loaded()

    # Perform logout
    dashboard.logout()

    # Validate logout success
    dashboard.verify_logout_successful()