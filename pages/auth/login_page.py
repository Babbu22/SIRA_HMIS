from playwright.sync_api import Page
from pages.base_page import BasePage
from pages.auth.dashboard_page import DashboardPage


class LoginPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

        self.username = page.locator("#txtUserID")
        self.password = page.locator("#txtPwd")
        self.login_btn = page.locator("[name='btnSave']")
        self.logout_icon = page.locator("//i[@title='Sign Out']")

    def open(self):
        self.open_url("http://192.168.1.3:85/webhmis/Account/login")

    def login(self, user: str, pwd: str) -> DashboardPage:

        # Wait until editable (ASP.NET safe)
        self.wait_until_editable("#txtUserID")
        self.wait_until_editable("#txtPwd")

        self.safe_fill(self.username, user)
        self.safe_fill(self.password, pwd)

        self.password.press("Tab")
        self.page.wait_for_timeout(500)

        # Click with postback handling
        with self.page.expect_navigation(wait_until="domcontentloaded"):
            self.safe_click(self.login_btn)

        self.wait_for_postback()

        # Success validation
        self.verify_element_visible(self.logout_icon)

        return DashboardPage(self.page)