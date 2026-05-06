import allure
import pytest
from pages.login_page import LoginPage


@pytest.mark.usefixtures("driver_context")
@allure.suite("Test Login")
@allure.feature("Login")
class TestLogin:

    @allure.title("Open Login Page URL")
    @pytest.mark.order(1)
    @pytest.mark.dependency(name="test_open_url")
    def test_open_url(self):
        self.logger.info("Opening the Base URL")
        with allure.step("Open the Base URL"):
            self.login_page.open_login_page()

    @allure.title("Valid Login")
    @pytest.mark.order(2)
    @pytest.mark.dependency(name="test_login", depends=["test_open_url"])
    def test_login(self):
        self.logger.info("Performing Login")
        with allure.step("Login with valid credentials"):
            self.login_page.login()

    @allure.title("Invalid Login - Wrong Password")
    @pytest.mark.order(3)
    @pytest.mark.dependency(name="test_invalid_login")
    def test_invalid_login(self):
        self.logger.info("Testing invalid login")
        with allure.step("Open login page"):
            self.login_page.open_login_page()
        with allure.step("Login with invalid credentials"):
            self.login_page.login_with_invalid_credentials("standard_user", "wrong_password")
        with allure.step("Verify error message is displayed"):
            error_msg = self.login_page.get_error_message()
            assert "Epic sadface" in error_msg, f"Expected error message but got: {error_msg}"
