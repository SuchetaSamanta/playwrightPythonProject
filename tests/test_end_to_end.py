import pytest
import time
from pages.registration_page import RegistrationPage
from pages.login_page import LoginPage
from utils.data_reader import get_registration_data

@pytest.mark.parametrize(
    "user",
    get_registration_data()
)
def test_end_to_end_flow(page, user):
    # Register a new user
    registration_page = RegistrationPage(page)
    registration_page.navigate()
    user["email"] = f"test{int(time.time())}@test.com"
    registration_page.register_user(**user)
    assert registration_page.get_registration_success_message() == \
           "Account Created Successfully"

    # Login with the registered user
    registration_page.click_login()
    login_page = LoginPage(page)
    login_page.page.wait_for_timeout(5000)
    login_page.login_user(user["email"], user["password"])
    login_page.page.wait_for_timeout(5000)
    assert login_page.verify_dashboard_url()


