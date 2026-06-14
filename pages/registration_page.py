#TODO: Need to add test for registration page.
# Also use method from confest.py to launch the browser and navigate to the registration page before running the test.
# Create method here and call it from test file to end to end run the test for registration page.

from playwright.sync_api import Page
from utils.config import BASE_URL

class RegistrationPage:

    def __init__(self, page: Page):
        self.page = page
        self.first_name = "#firstName"
        self.last_name = "#lastName"
        self.email = "#userEmail"
        self.phone_number = "#userMobile"
        self.occupation = "xpath=//select[@formcontrolname='occupation']"
        self.male_radio = "input[value='Male']"
        self.female_radio = "input[value='Female']"
        self.password = "#userPassword"
        self.confirm_password = "#confirmPassword"
        self.age_checkbox = "input[type='checkbox'][formcontrolname='required']"
        self.reg_btn = "#login"
        self.success_reg_msg = "xpath=//h1[text()='Account Created Successfully']"
        self.click_login_btn = "xpath=//button[text()='Login']"

    def navigate(self):
        self.page.goto(f"{BASE_URL}/client/#/auth/register")

    def enter_first_name(self, fname):
        self.page.fill(self.first_name, fname)

    def enter_last_name(self, lname):
        self.page.fill(self.last_name, lname)

    def enter_email(self, email):
        self.page.fill(self.email, email)

    def enter_phone_number(self, phone):
        self.page.fill(self.phone_number, phone)

    def enter_password(self, password):
        self.page.fill(self.password, password)

    def enter_confirm_password(self, confirm_password):
        self.page.fill(self.confirm_password, confirm_password)

    def select_occupation(self, occupation):
        self.page.locator(
            self.occupation
        ).select_option(label=occupation)

    def select_gender(self, gender):

        if gender.lower() == "male":
            self.page.locator(
                self.male_radio
            ).check()

        elif gender.lower() == "female":
            self.page.locator(
                self.female_radio
            ).check()

    def accept_terms(self):
        self.page.locator(
            self.age_checkbox
        ).check()

    def click_register(self):
        self.page.click(self.reg_btn)

    def get_registration_success_message(self):
        return self.page.locator(
            self.success_reg_msg
        ).text_content()

    def click_login(self):
        self.page.locator(
            self.click_login_btn
        ).click()

    def register_user(self,
                      fname,
                      lname,
                      email,
                      phone,
                      password,
                      confirm_password,
                      occupation,
                      gender):
        self.enter_first_name(fname)
        self.enter_last_name(lname)
        self.enter_email(email)
        self.enter_phone_number(phone)
        self.enter_password(password)
        self.enter_confirm_password(confirm_password)
        self.select_occupation(occupation)
        self.select_gender(gender)
        self.accept_terms()
        self.click_register()
