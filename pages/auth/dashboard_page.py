from pages.base_page import BasePage


class DashboardPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.logout_icon = page.get_by_title("Sign Out")
        self.user_label = page.get_by_text("System Administrator", exact=True)
        self.login_button = page.get_by_text("Sign In")

    # ---------------------------
    # Validations
    # ---------------------------

    def verify_dashboard_loaded(self):
        self.verify_element_visible(self.logout_icon)
        self.verify_element_visible(self.user_label)

    def verify_logout_successful(self):
        # Validate URL
        assert "Login" in self.get_url()
        self.verify_element_visible(self.login_button)

    # ---------------------------
    # Actions
    # ---------------------------

    def logout(self):
        self.safe_click(self.logout_icon)
        self.wait_for_postback()