from selenium import webdriver
from pages.calculator_page import CalculatorPage


def test_slow_calculator():
    driver = webdriver.Chrome()
    calculator = CalculatorPage(driver)

    calculator.open()
    calculator.set_delay(45)
    for key in ["7", "+", "8", "="]:
        calculator.click_button(key)
    calculator.wait_result("15", timeout=50)
    result = calculator.get_result()

    driver.quit()

    assert result == "15"
