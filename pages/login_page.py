import logging
import allure
from selenium.common.exceptions import TimeoutException
from config.environment.settings import BASE_URL, USERNAME, PASSWORD
from pages.base_page import BasePage
from locators.page_locators import LoginPageLocators
from utils.helpers import take_screenshot


class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.logger = logging.getLogger(__name__)
        self.logger.debug("Initializing Login Page")

    def open_login_page(self):
        self.logger.debug(f"Navigating to: {BASE_URL}")
        try:
            if not hasattr(self, 'driver'):
                self.logger.error("Driver is not initialized")
                raise AttributeError("Driver is not initialized")
            self.driver.get(BASE_URL)
            self.logger.info("Login Page Opened")
            screenshot_path = take_screenshot(self.driver, name="login_page_opened")
            allure.attach.file(str(screenshot_path), name="login_page_opened",
                               attachment_type=allure.attachment_type.PNG)
        except TimeoutException as e:
            self.logger.error(f"Failed to open base url: {e}")
            screenshot = take_screenshot(self.driver, name="login_page_open_error")
            allure.attach.file(str(screenshot), name="login_page_open_error",
                               attachment_type=allure.attachment_type.PNG)
            raise

    def login(self):
        try:
            self.logger.info("Entering Username")
            self.enter_text(LoginPageLocators.Username, USERNAME)
            self.logger.info("Entering Password")
            self.enter_text(LoginPageLocators.Password, PASSWORD)
            self.logger.info("Clicking Login Button")
            self.click(LoginPageLocators.Login_Button)
            screenshot_path = take_screenshot(self.driver, name="login_success")
            allure.attach.file(str(screenshot_path), name="login_success",
                               attachment_type=allure.attachment_type.PNG)
        except TimeoutException as e:
            self.logger.error(f"Failed to login: {e}")
            screenshot = take_screenshot(self.driver, name="login_fail")
            allure.attach.file(str(screenshot), name="login_fail",
                               attachment_type=allure.attachment_type.PNG)
            raise

    def login_with_invalid_credentials(self, username, password):
        """Used for negative test cases."""
        try:
            self.logger.info(f"Attempting login with invalid credentials: {username}")
            self.enter_text(LoginPageLocators.Username, username)
            self.enter_text(LoginPageLocators.Password, password)
            self.click(LoginPageLocators.Login_Button)
            screenshot_path = take_screenshot(self.driver, name="invalid_login_attempt")
            allure.attach.file(str(screenshot_path), name="invalid_login_attempt",
                               attachment_type=allure.attachment_type.PNG)
        except TimeoutException as e:
            self.logger.error(f"Failed during invalid login attempt: {e}")
            raise

    def get_error_message(self):
        return self.get_text(LoginPageLocators.Error_Message)
