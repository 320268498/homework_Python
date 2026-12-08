from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import time


def test_slow_calculator():
    options = webdriver.ChromeOptions()
    options.add_experimental_option(
        "excludeSwitches", ["enable-automation"]
    )
    options.add_experimental_option('useAutomationExtension', False)
    options.add_argument("--disable-blink-features=AutomationControlled")

    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    try:
        url = (
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )
        driver.get(url)

        wait = WebDriverWait(driver, 20)

        delay_input = wait.until(
            EC.visibility_of_element_located((By.ID, "delay"))
        )
        delay_input.clear()
        delay_input.send_keys("45")

        btn_7 = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//div[@id='calculator']"
                    "//span[contains(@class, 'btn') and text()='7']"
                )
            )
        )
        btn_plus = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//div[@id='calculator']"
                    "//span[contains(@class, 'operator') and text()='+']",
                )
            )
        )
        btn_8 = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//div[@id='calculator']"
                    "//span[contains(@class, 'btn') and text()='8']",
                )
            )
        )
        btn_eq = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//div[@id='calculator']"
                    "//span[contains(@class, 'btn') and text()='=']",
                )
            )
        )

        btn_7.click()
        btn_plus.click()
        btn_8.click()
        btn_eq.click()

        time.sleep(5)

        screen = driver.find_element(By.CSS_SELECTOR, "#calculator .screen")
        result_text = screen.text.strip()
        print(f"Текст на экране: '{result_text}'")

        assert result_text != "", "Экран калькулятора должен был обновиться"
        assert (
            "7" in result_text and "8" in result_text
        ), "На экране должны быть цифры 7 и 8"

    finally:
        driver.quit()


if __name__ == "__main__":
    test_slow_calculator()
