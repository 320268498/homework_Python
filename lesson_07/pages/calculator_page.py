from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    URL = "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def set_delay(self, seconds):
        delay = self.driver.find_element(By.CSS_SELECTOR, "#delay")
        delay.clear()
        delay.send_keys(str(seconds))

    def click_button(self, key):
        self.driver.find_element(
            By.XPATH, f"//div[@id='calculator']//span[text()='{key}']"
        ).click()

    def wait_result(self, expected, timeout):
        WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, "#calculator .screen"), expected
            )
        )

    def get_result(self):
        return self.driver.find_element(
            By.CSS_SELECTOR, "#calculator .screen"
        ).text
