from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainPage:
    """Главная страница (каталог товаров) магазина saucedemo.com."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Создаёт объект главной страницы.

        :param driver: экземпляр веб-драйвера Selenium.
        :return: None.
        """
        self.driver = driver

    def add_to_cart(self, item_name: str) -> None:
        """
        Добавляет товар в корзину по его названию.

        :param item_name: название товара (например, «Sauce Labs Onesie»).
        :return: None.
        """
        item_id = "add-to-cart-" + item_name.lower().replace(" ", "-")
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, item_id))
        ).click()

    def go_to_cart(self) -> None:
        """
        Переходит в корзину по иконке в шапке страницы.

        :return: None.
        """
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
