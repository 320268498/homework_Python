import allure
from selenium import webdriver
from pages.calculator_page import CalculatorPage


@allure.title("Сложение 7 + 8 на медленном калькуляторе")
@allure.description(
    "Открываем медленный калькулятор, устанавливаем задержку 45 секунд, "
    "вычисляем 7 + 8 и проверяем, что через 45 секунд на экране "
    "отображается результат 15."
)
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.CRITICAL)
def test_slow_calculator():
    with allure.step("Запустить браузер Chrome"):
        driver = webdriver.Chrome()
        calculator = CalculatorPage(driver)

    with allure.step("Открыть страницу калькулятора"):
        calculator.open()

    with allure.step("Установить задержку 45 секунд"):
        calculator.set_delay(45)

    with allure.step("Нажать кнопки 7 + 8 ="):
        for key in ["7", "+", "8", "="]:
            calculator.click_button(key)

    with allure.step("Дождаться результата и получить его с экрана"):
        calculator.wait_result("15", timeout=50)
        result = calculator.get_result()

    with allure.step("Закрыть браузер"):
        driver.quit()

    with allure.step("Проверить, что результат равен 15"):
        assert result == "15"
