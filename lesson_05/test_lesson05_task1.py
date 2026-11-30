from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_navigation():
    driver = webdriver.Chrome()
    driver.implicitly_wait(5)

    try:
        base_url = "https://httpbin.qa-territory.online"
        driver.get(base_url)

        # Ждём ссылку "HTML Form" и кликаем по ней
        form_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT, "HTML Form"))
        )
        form_link.click()

        # Проверяем, что URL изменился на /forms/post
        WebDriverWait(driver, 10).until(
            EC.url_contains("/forms/post")
        )
        assert "/forms/post" in driver.current_url

        # Возвращаемся назад
        driver.back()

        # Проверяем, что вернулись на исходный URL
        WebDriverWait(driver, 10).until(
            EC.url_to_be(base_url + "/")
        )
        assert driver.current_url == base_url + "/"

    finally:
        driver.quit()
