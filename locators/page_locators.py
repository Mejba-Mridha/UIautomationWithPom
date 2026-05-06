from selenium.webdriver.common.by import By


class LoginPageLocators:
    Username = (By.XPATH, "//input[@id='user-name']")
    Password = (By.XPATH, "//input[@id='password']")
    Login_Button = (By.XPATH, "//input[@id='login-button']")
    Error_Message = (By.XPATH, "//h3[@data-test='error']")


class InventoryPageLocators:
    Page_Title = (By.XPATH, "//span[@class='title']")
    Product_List = (By.XPATH, "//div[@class='inventory_list']")
    First_Add_To_Cart = (By.XPATH, "(//button[contains(@id,'add-to-cart')])[1]")
    Cart_Icon = (By.XPATH, "//a[@class='shopping_cart_link']")
    Cart_Badge = (By.XPATH, "//span[@class='shopping_cart_badge']")


class CartPageLocators:
    Cart_Title = (By.XPATH, "//span[@class='title']")
    Cart_Items = (By.XPATH, "//div[@class='cart_item']")
    Checkout_Button = (By.XPATH, "//button[@id='checkout']")
    Remove_Button = (By.XPATH, "(//button[contains(@id,'remove')])[1]")
