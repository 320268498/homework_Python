from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    """
    Страница «медленного» калькулятора.

    Позволяет открыть калькулятор, задать задержку вычисления,
    нажимать кнопки и получать результат с экрана.
    """

    URL = (
        "https://bonigarcia.dev/selenium-webdriver-java/"
        "slow-calculator.html"
    )

    def __init__(self, driver: WebDriver) -> None:
        """
        Создаёт объект страницы калькулятора.

        :param driver: экземпляр веб-драйвера Selenium.
        :return: None.
        """
        self.driver = driver

    def open(self) -> None:
        """
        Открывает страницу калькулятора в браузере.

        :return: None.
        """
        self.driver.get(self.URL)

    def set_delay(self, seconds: int) -> None:
        """
        Вводит задержку вычисления в поле «delay».

        :param seconds: задержка в секундах.
        :return: None.
        """
        delay = self.driver.find_element(By.CSS_SELECTOR, "#delay")
        delay.clear()
        delay.send_keys(str(seconds))

    def click_button(self, key: str) -> None:
        """
        Нажимает кнопку калькулятора с указанным текстом.

        :param key: текст на кнопке (например, «7», «+», «=»).
        :return: None.
        """
        self.driver.find_element(
            By.XPATH, f"//div[@id='calculator']//span[text()='{key}']"
        ).click()

    def wait_result(self, expected: str, timeout: int) -> None:
        """
        Ожидает появления ожидаемого текста на экране калькулятора.

        :param expected: ожидаемый результат на экране.
        :param timeout: максимальное время ожидания в секундах.
        :return: None.
        """
        WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, "#calculator .screen"), expected
            )
        )

    def get_result(self) -> str:
        """
        Возвращает текст, отображаемый на экране калькулятора.

        :return: текущий результат на экране.
        """
        return self.driver.find_element(
            By.CSS_SELECTOR, "#calculator .screen"
        ).text
