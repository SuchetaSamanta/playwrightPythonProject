from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.email = "#userEmail"
        self.password = "#userPassword"
        self.login_btn = "#login"

    def enter_email(self, email):
        self.page.fill(self.email, email)

    def enter_password(self, password):
        self.page.fill(self.password, password)

    def click_login(self):
        self.page.click(self.login_btn)

    def login_user(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()

    def verify_dashboard_url(self):
        return "client/#/dashboard/dash" in self.page.url