from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_form_submission():
    driver = webdriver.Chrome()
    driver.implicitly_wait(5)

    try:
        driver.get("https://httpbin.qa-territory.online/forms/post")

        name_field = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.NAME, "custname"))
        )
        name_field.send_keys("Анастасия")

        submit_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='Submit']"))
        )
        submit_button.click()

        form_url = "https://httpbin.qa-territory.online/forms/post"
        WebDriverWait(driver, 10).until(
            EC.url_changes(form_url)
        )
        assert driver.current_url != form_url

    finally:
        driver.quit()
