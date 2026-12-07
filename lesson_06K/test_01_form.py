from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_form_required_fields():
    driver = webdriver.Edge()
    try:
        url = "https://bonigarcia.dev/selenium-webdriver-java/data-types.html"
        driver.get(url)

        driver.find_element(By.NAME, "first-name").send_keys("Иван")
        driver.find_element(By.NAME, "last-name").send_keys("Петров")
        driver.find_element(By.NAME, "address").send_keys("Ленина, 55-3")
        driver.find_element(By.NAME, "city").send_keys("Москва")
        driver.find_element(By.NAME, "country").send_keys("Россия")
        driver.find_element(By.NAME, "e-mail").send_keys("test@skypro.com")
        driver.find_element(By.NAME, "phone").send_keys("+798589998787")
        driver.find_element(By.NAME, "job-position").send_keys("QA")
        driver.find_element(By.NAME, "company").send_keys("SkyPro")

        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        wait = WebDriverWait(driver, 10)

        zip_field = wait.until(
            EC.visibility_of_element_located((By.ID, "zip-code"))
        )
        classes_zip = zip_field.get_attribute("class").split()
        assert (
            "alert-danger" in classes_zip
        ), "Поле Zip code должно быть подсвечено красным"

        fields = [
            ("first-name", "Имя"),
            ("last-name", "Фамилия"),
            ("address", "Адрес"),
            ("e-mail", "E-mail"),
            ("phone", "Номер телефона"),
            ("city", "Город"),
            ("country", "Страна"),
            ("job-position", "Должность"),
            ("company", "Компания"),
        ]
        for field_id, label in fields:
            el = wait.until(EC.visibility_of_element_located((By.ID, field_id)))
            cls = el.get_attribute("class").split()
            assert "alert-success" in cls, f"{label} должен быть подсвечен зелёным"

    finally:
        driver.quit()
