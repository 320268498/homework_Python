from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    """Страница оформления заказа интернет-магазина saucedemo.com."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Создаёт объект страницы оформления заказа.

        :param driver: экземпляр веб-драйвера Selenium.
        :return: None.
        """
        self.driver = driver

    def fill_form(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        """
        Заполняет форму покупателя и нажимает «Continue».

        :param first_name: имя покупателя.
        :param last_name: фамилия покупателя.
        :param postal_code: почтовый индекс.
        :return: None.
        """
        self.driver.find_element(By.ID, "first-name").send_keys(first_name)
        self.driver.find_element(By.ID, "last-name").send_keys(last_name)
        self.driver.find_element(By.ID, "postal-code").send_keys(postal_code)
        self.driver.find_element(By.ID, "continue").click()

    def get_total(self) -> str:
        """
        Ожидает появления итоговой суммы и возвращает её текст.

        :return: строка с итоговой суммой (например, «Total: $58.29»).
        """
        total = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "summary_total_label")
            )
        )
        return total.text
