from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_dynamic_loading(driver):
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")

    start_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#start button"))
    )
    start_button.click()

    hello_text = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "#finish"))
    )

    driver.save_screenshot("lesson_06/screenshot_dynamic_loading.png")

    assert hello_text.text == "Hello World!"
