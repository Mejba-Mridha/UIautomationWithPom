import time
from config.environment.base_config import BaseConfig
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def take_screenshot(driver, name):
    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    screenshot_dir = BaseConfig.SCREENSHOT_DIR
    screenshot_dir.mkdir(parents=True, exist_ok=True)
    screenshot_path = screenshot_dir / f"{name}_{timestamp}.png"
    driver.save_screenshot(str(screenshot_path))
    return screenshot_path


def highlight_element(driver, locator):
    try:
        element = WebDriverWait(driver, timeout=30).until(
            EC.visibility_of_element_located(locator)
        )
        driver.execute_script("arguments[0].style.border='3px solid red';", element)
        time.sleep(1)
        driver.execute_script("arguments[0].style.border='';", element)
    except Exception as e:
        print(f"Failed to highlight element: {e}")
