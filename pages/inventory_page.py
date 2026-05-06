import logging
import allure
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage
from locators.page_locators import InventoryPageLocators
from utils.helpers import take_screenshot


class InventoryPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.logger = logging.getLogger(__name__)
        self.logger.debug("Initializing Inventory Page")

    def is_inventory_page_loaded(self):
        self.logger.info("Checking if Inventory Page is loaded")
        return self.is_element_visible(InventoryPageLocators.Page_Title)

    def get_page_title(self):
        return self.get_text(InventoryPageLocators.Page_Title)

    def add_first_product_to_cart(self):
        try:
            self.logger.info("Adding first product to cart")
            self.click(InventoryPageLocators.First_Add_To_Cart)
            screenshot_path = take_screenshot(self.driver, name="product_added_to_cart")
            allure.attach.file(str(screenshot_path), name="product_added_to_cart",
                               attachment_type=allure.attachment_type.PNG)
        except TimeoutException as e:
            self.logger.error(f"Failed to add product to cart: {e}")
            raise

    def get_cart_badge_count(self):
        return self.get_text(InventoryPageLocators.Cart_Badge)

    def go_to_cart(self):
        self.logger.info("Navigating to Cart")
        self.click(InventoryPageLocators.Cart_Icon)
        screenshot_path = take_screenshot(self.driver, name="navigated_to_cart")
        allure.attach.file(str(screenshot_path), name="navigated_to_cart",
                           attachment_type=allure.attachment_type.PNG)
