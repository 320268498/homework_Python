import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_slow_calculator_result():
    driver = webdriver.Chrome()
    try:
        url = (
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )
        driver.get(url)

        delay_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "delay"))
        )
        delay_input.clear()
        delay_input.send_keys("45")

        btn_7 = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='7']"))
        )
        btn_7.click()

        btn_plus = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='+']"))
        )
        btn_plus.click()

        btn_8 = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='8']"))
        )
        btn_8.click()

        btn_eq = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='=']"))
        )
        start = time.time()
        btn_eq.click()

        result = WebDriverWait(driver, 60).until(
            EC.visibility_of_element_located((By.ID, "result"))
        )
        elapsed = time.time() - start

        assert (
            elapsed >= 45
        ), f"Результат появился слишком быстро: {elapsed:.1f} сек"
        assert (
            result.text.strip() == "15"
        ), f"Ожидался результат 15, получено: {result.text}"

    finally:
        driver.quit()
