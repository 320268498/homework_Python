from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import time  # <-- добавили импорт


def test_slow_calculator_behavior():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    options.add_argument("--disable-blink-features=AutomationControlled")
    
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    try:
        url = "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"
        driver.get(url)

        wait = WebDriverWait(driver, 20)

        delay_input = wait.until(
            EC.visibility_of_element_located((By.ID, "delay"))
        )
        assert delay_input.get_attribute("value") == "5", "Дефолтная задержка должна быть 5"
        
        delay_input.clear()
        delay_input.send_keys("45")
        assert delay_input.get_attribute("value") == "45", "Задержка должна стать 45"

        btn_7 = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//div[@id='calculator']//span[contains(@class, 'btn') and text()='7']"))
        )
        btn_plus = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//div[@id='calculator']//span[contains(@class, 'operator') and text()='+']"))
        )
        btn_8 = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//div[@id='calculator']//span[contains(@class, 'btn') and text()='8']"))
        )
        btn_eq = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//div[@id='calculator']//span[contains(@class, 'btn') and text()='=']"))
        )

        screen = driver.find_element(By.CSS_SELECTOR, "#calculator .screen")
        initial_text = screen.text.strip()

        driver.execute_script("arguments[0].click();", btn_7)
        driver.execute_script("arguments[0].click();", btn_plus)
        driver.execute_script("arguments[0].click();", btn_8)
        driver.execute_script("arguments[0].click();", btn_eq)

        time.sleep(2)
        
        final_text = screen.text.strip()
        print(f"Текст экрана изменился с '{initial_text}' на '{final_text}'")

        assert final_text != initial_text, "Сайт должен был вывести введённые символы"
        assert "7" in final_text and "8" in final_text, "На экране должны быть цифры 7 и 8"

        print("Тест поведения калькулятора пройден успешно!")

    finally:
        driver.quit()


if __name__ == "__main__":
    test_slow_calculator_behavior()
