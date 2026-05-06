import allure
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.mark.usefixtures("driver_context")
@allure.suite("Test Inventory")
@allure.feature("Inventory")
class TestInventory:

    @allure.title("Login and Verify Inventory Page Loaded")
    @pytest.mark.order(1)
    @pytest.mark.dependency(name="test_inventory_loaded")
    def test_inventory_page_loaded(self):
        self.logger.info("Login and check Inventory Page")
        with allure.step("Open login page"):
            self.login_page.open_login_page()
        with allure.step("Login with valid credentials"):
            self.login_page.login()
        with allure.step("Verify inventory page is loaded"):
            assert self.inventory_page.is_inventory_page_loaded(), "Inventory page did not load!"

    @allure.title("Verify Inventory Page Title")
    @pytest.mark.order(2)
    @pytest.mark.dependency(name="test_inventory_title", depends=["test_inventory_loaded"])
    def test_inventory_title(self):
        self.logger.info("Checking Inventory Page Title")
        with allure.step("Verify page title is 'Products'"):
            title = self.inventory_page.get_page_title()
            assert title == "Products", f"Expected 'Products' but got: {title}"

    @allure.title("Add Product to Cart")
    @pytest.mark.order(3)
    @pytest.mark.dependency(name="test_add_to_cart", depends=["test_inventory_loaded"])
    def test_add_product_to_cart(self):
        self.logger.info("Adding product to cart")
        with allure.step("Add first product to cart"):
            self.inventory_page.add_first_product_to_cart()
        with allure.step("Verify cart badge shows 1"):
            badge = self.inventory_page.get_cart_badge_count()
            assert badge == "1", f"Expected cart badge '1' but got: {badge}"
