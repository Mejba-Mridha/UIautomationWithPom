import logging
import os
import shutil
import allure
import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config.environment.base_config import BaseConfig
from utils.helpers import take_screenshot


def clean_directory(directory):
    if os.path.exists(directory):
        for filename in os.listdir(directory):
            file_path = os.path.join(directory, filename)
            try:
                if os.path.isfile(file_path) or os.path.islink(file_path):
                    os.unlink(file_path)
                elif os.path.isdir(file_path):
                    shutil.rmtree(file_path)
            except Exception as e:
                print(f"Failed to delete {file_path}. Reason: {e}")
    else:
        os.makedirs(directory, exist_ok=True)


def pytest_sessionstart(session):
    clean_directory(BaseConfig.SCREENSHOT_DIR)
    clean_directory(BaseConfig.LOGS_DIR)
    clean_directory(BaseConfig.ALLURE_RESULTS)
    print("Cleaned Screenshot, Logs and Allure report folders")


def pytest_addoption(parser):
    parser.addoption(
        "--test-browser", action="store", default="chrome",
        help="Browser to use: chrome or firefox"
    )
    parser.addoption(
        "--headless", action="store", default="False",
        help="Run in headless mode"
    )


@pytest.fixture(scope='session')
def driver(pytestconfig):
    browser_name = BaseConfig.BROWSER
    print(f"Browser: {browser_name}")
    headless = BaseConfig.HEADLESS
    print(f"Headless: {headless}")

    if browser_name == 'chrome':
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=options
        )
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    yield driver
    driver.quit()


@pytest.fixture(scope="class")
def driver_context(driver, request):
    try:
        driver.delete_all_cookies()
        request.cls.driver = driver
        request.cls.login_page = LoginPage(driver)
        request.cls.inventory_page = InventoryPage(driver)
        request.cls.logger = logging.getLogger(__name__)
        yield driver
    finally:
        try:
            screenshot_path = take_screenshot(driver, request.node.name)
            allure.attach.file(
                str(screenshot_path),
                name=f"{request.node.name}_screenshot",
                attachment_type=allure.attachment_type.PNG,
            )
        except Exception as e:
            print(f"Failed to take screenshot: {e}")
