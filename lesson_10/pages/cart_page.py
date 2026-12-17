from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class CartPage:
    """Страница корзины интернет-магазина saucedemo.com."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Создаёт объект страницы корзины.

        :param driver: экземпляр веб-драйвера Selenium.
        :return: None.
        """
        self.driver = driver

    def get_items(self) -> list[str]:
        """
        Возвращает названия всех товаров в корзине.

        :return: список названий товаров.
        """
        items = self.driver.find_elements(By.CLASS_NAME, "inventory_item_name")
        return [item.text for item in items]

    def click_checkout(self) -> None:
        """
        Нажимает кнопку «Checkout» для перехода к оформлению заказа.

        :return: None.
        """
        self.driver.find_element(By.ID, "checkout").click()
