from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_multiple_elements():
    driver = webdriver.Chrome()
    driver.implicitly_wait(5)

    try:
        driver.get("https://httpbin.qa-territory.online/links/10")

        # Все ссылки на странице (тег <a>)
        links = WebDriverWait(driver, 10).until(
            EC.visibility_of_all_elements_located((By.TAG_NAME, "a"))
        )

        # Количество ссылок равно 9
        assert len(links) == 9

        # Все ссылки отображаются на странице
        for link in links:
            assert link.is_displayed()

        # Текст первой ссылки содержит "1"
        assert "1" in links[0].text

    finally:
        driver.quit()
