from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager


def test_saucedemo_checkout_total():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    try:

        driver.get("https://www.saucedemo.com")
        
        wait = WebDriverWait(driver, 20)  # увеличено до 20 сек

        wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        items = [
            ("add-to-cart-sauce-labs-backpack", "Sauce Labs Backpack"),
            ("add-to-cart-sauce-labs-bolt-t-shirt", "Sauce Labs Bolt T-Shirt"),
            ("add-to-cart-sauce-labs-onesie", "Sauce Labs Onesie"),
        ]
        for item_id, name in items:
            wait.until(EC.element_to_be_clickable((By.ID, item_id))).click()

        cart_link = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
        )
        cart_link.click()

        wait.until(EC.presence_of_element_located((By.CLASS_NAME, "cart_item")))

        checkout_btn = wait.until(
            EC.element_to_be_clickable((By.ID, "checkout"))
        )
        checkout_btn.click()

        wait.until(EC.presence_of_element_located((By.ID, "first-name")))

        driver.find_element(By.ID, "first-name").send_keys("Имя")
        driver.find_element(By.ID, "last-name").send_keys("Фамилия")
        driver.find_element(By.ID, "postal-code").send_keys("123456")
        driver.find_element(By.ID, "continue").click()

        total_label = wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "summary_total_label"))
        )
        total_text = total_label.text.strip()
        
        assert total_text == "Total: $58.29", f"Итоговая сумма должна быть Total: $58.29, получено: {total_text}"

    finally:
        driver.quit()


if __name__ == "__main__":
    test_saucedemo_checkout_total()
