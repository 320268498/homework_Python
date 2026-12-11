from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_slow_calculator():
    driver = webdriver.Chrome()
    try:
        driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )

        delay = driver.find_element(By.ID, "delay")
        delay.clear()
        delay.send_keys("45")

        for key in ["7", "+", "8", "="]:
            driver.find_element(
                By.XPATH, f"//span[text()='{key}']"
            ).click()

        WebDriverWait(driver, 50).until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, ".screen"), "15"
            )
        )

        result = driver.find_element(By.CSS_SELECTOR, ".screen").text
        assert result == "15", f"Ожидали 15, получили {result}"
    finally:
        driver.quit()
