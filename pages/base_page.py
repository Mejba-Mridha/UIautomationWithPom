import logging
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import take_screenshot
from utils.logger import setup_logger


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout=30)
        self.logger = setup_logger(self.__class__.__name__, logging.DEBUG)
        self.logger.debug(f"BasePage initialized with driver: {self.driver}")

    def click(self, locator):
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
            self.logger.debug(f"Clicked: {locator}")
        except Exception as e:
            self.logger.error(f"Failed to click {locator}: {e}")
            screenshot = take_screenshot(self.driver, name=f"click_error")
            allure.attach.file(str(screenshot), name=f"click_{locator}_error",
                               attachment_type=allure.attachment_type.PNG)
            raise

    def enter_text(self, locator, text):
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            element.clear()
            element.send_keys(text)
            self.logger.debug(f"Entered text in: {locator}")
        except Exception as e:
            self.logger.error(f"Failed to enter text in {locator}: {e}")
            screenshot = take_screenshot(self.driver, name=f"enter_text_error")
            allure.attach.file(str(screenshot), name=f"entered_{locator}_error",
                               attachment_type=allure.attachment_type.PNG)
            raise

    def get_text(self, locator):
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            text = element.text
            self.logger.debug(f"Got text '{text}' from: {locator}")
            return text
        except Exception as e:
            self.logger.error(f"Failed to get text from {locator}: {e}")
            screenshot = take_screenshot(self.driver, name=f"get_text_error")
            allure.attach.file(str(screenshot), name=f"get_text_{locator}_error",
                               attachment_type=allure.attachment_type.PNG)
            raise

    def is_element_visible(self, locator):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            self.logger.debug(f"Element is visible: {locator}")
            return True
        except Exception:
            self.logger.debug(f"Element is NOT visible: {locator}")
            return False
