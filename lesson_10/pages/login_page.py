from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class LoginPage:
    """Страница авторизации интернет-магазина saucedemo.com."""

    URL = "https://www.saucedemo.com/"

    def __init__(self, driver: WebDriver) -> None:
        """
        Создаёт объект страницы авторизации.

        :param driver: экземпляр веб-драйвера Selenium.
        :return: None.
        """
        self.driver = driver

    def open(self) -> None:
        """
        Открывает страницу авторизации в браузере.

        :return: None.
        """
        self.driver.get(self.URL)

    def enter_username(self, username: str) -> None:
        """
        Вводит имя пользователя в поле логина.

        :param username: имя пользователя.
        :return: None.
        """
        self.driver.find_element(By.ID, "user-name").send_keys(username)

    def enter_password(self, password: str) -> None:
        """
        Вводит пароль в поле пароля.

        :param password: пароль пользователя.
        :return: None.
        """
        self.driver.find_element(By.ID, "password").send_keys(password)

    def click_login(self) -> None:
        """
        Нажимает кнопку «Login».

        :return: None.
        """
        self.driver.find_element(By.ID, "login-button").click()

    def login(self, username: str, password: str) -> None:
        """
        Выполняет полную авторизацию: логин, пароль и нажатие кнопки.

        :param username: имя пользователя.
        :param password: пароль пользователя.
        :return: None.
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
