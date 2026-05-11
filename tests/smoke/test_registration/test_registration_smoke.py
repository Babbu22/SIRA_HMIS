import pytest
from pages.registration.registration_page import RegistrationPage


@pytest.mark.smoke
def test_registration_smoke(login_setup):

    registration = RegistrationPage(login_setup.page)

    registration.navigate_to_registration()

    registration.register_minimal()

    registration.verify_registration_success()