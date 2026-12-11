from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_form_required_fields():
    driver = webdriver.Edge()
    try:
        driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "data-types.html"
        )

        data = {
            "first-name": "Иван",
            "last-name": "Петров",
            "address": "Ленина, 55-3",
            "e-mail": "test@skypro.com",
            "phone": "+7985899745",
            "city": "Москва",
            "country": "Россия",
            "job-position": "QA",
            "company": "SkyPro",
        }
        for name, value in data.items():
            driver.find_element(By.NAME, name).send_keys(value)

        driver.find_element(
            By.CSS_SELECTOR, "button[type='submit']"
        ).click()

        wait = WebDriverWait(driver, 10)
        zip_code = wait.until(
            EC.visibility_of_element_located((By.ID, "zip-code"))
        )

        assert "alert-danger" in zip_code.get_attribute("class"), \
            "Zip code должен быть подсвечен красным"

        for field_id in data:
            cls = driver.find_element(By.ID, field_id).get_attribute("class")
            assert "alert-success" in cls, \
                f"{field_id} должен быть подсвечен зелёным"
    finally:
        driver.quit()
