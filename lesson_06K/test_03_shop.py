from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_saucedemo_checkout_total():
    driver = webdriver.Firefox()
    try:
        driver.get("https://www.saucedemo.com")

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "user-name"))
        ).send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        items = [
            ("Sauce Labs Backpack", "add-to-cart-sauce-labs-backpack"),
            ("Sauce Labs Bolt T-Shirt", "add-to-cart-sauce-labs-bolt-t-shirt"),
            ("Sauce Labs Onesie", "add-to-cart-sauce-labs-onesie"),
        ]
        for _, btn_id in items:
            WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.ID, btn_id))
            ).click()

        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "checkout"))
        ).click()

        driver.find_element(By.ID, "firstName").send_keys("Имя")
        driver.find_element(By.ID, "lastName").send_keys("Фамилия")
        driver.find_element(By.ID, "postalCode").send_keys("123456")
        driver.find_element(By.ID, "continue").click()

        total = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "summary_total_label")
            )
        ).text

        assert (
            total == "$58.29"
        ), f"Итоговая сумма должна быть $58.29, получено: {total}"

    finally:
        driver.quit()
