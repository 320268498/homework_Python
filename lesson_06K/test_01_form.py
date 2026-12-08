from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_form_required_fields():
    driver = webdriver.Edge()
    try:
        url = (
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "data-types.html"
        )
        driver.get(url)

        driver.find_element(By.NAME, "firstName").send_keys("Иван")
        driver.find_element(By.NAME, "lastName").send_keys("Петров")
        driver.find_element(By.NAME, "address").send_keys("Ленина, 55-3")
        driver.find_element(By.NAME, "city").send_keys("Москва")
        driver.find_element(By.NAME, "country").send_keys("Россия")
        driver.find_element(By.NAME, "email").send_keys("test@skypro.com")
        driver.find_element(By.NAME, "phone").send_keys("+798589998787")
        driver.find_element(By.NAME, "jobPosition").send_keys("QA")
        driver.find_element(By.NAME, "company").send_keys("SkyPro")

        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        wait = WebDriverWait(driver, 10)

        zip_field = wait.until(
            EC.visibility_of_element_located((By.NAME, "zipCode"))
        )
        classes = zip_field.get_attribute("class") or ""
        assert (
            "is-invalid" in classes
        ), "Поле Zip code должно быть подсвечено красным"

        fields = [
            ("firstName", "First name"),
            ("lastName", "Last name"),
            ("address", "Address"),
            ("email", "Email"),
            ("phone", "Phone number"),
            ("city", "City"),
            ("country", "Country"),
            ("jobPosition", "Job position"),
            ("company", "Company"),
        ]
        for name, label in fields:
            el = driver.find_element(By.NAME, name)
            cls = el.get_attribute("class") or ""
            assert "is-valid" in cls, f"{label} должен быть подсвечен зелёным"

    finally:
        driver.quit()
