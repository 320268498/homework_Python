import allure
from selenium import webdriver
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

ITEMS = [
    "Sauce Labs Backpack",
    "Sauce Labs Bolt T-Shirt",
    "Sauce Labs Onesie",
]


@allure.title("Итоговая сумма заказа из трёх товаров")
@allure.description(
    "Авторизуемся под standard_user, добавляем в корзину три товара, "
    "оформляем заказ и проверяем состав корзины и итоговую сумму "
    "Total: $58.29."
)
@allure.feature("Интернет-магазин")
@allure.severity(allure.severity_level.BLOCKER)
def test_shop_total():
    with allure.step("Запустить браузер Firefox"):
        driver = webdriver.Firefox()

    with allure.step("Открыть сайт и авторизоваться как standard_user"):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

    with allure.step("Добавить товары в корзину и перейти в неё"):
        main_page = MainPage(driver)
        for item in ITEMS:
            with allure.step(f"Добавить в корзину: {item}"):
                main_page.add_to_cart(item)
        main_page.go_to_cart()

    with allure.step("Получить список товаров и нажать Checkout"):
        cart_page = CartPage(driver)
        cart_items = cart_page.get_items()
        cart_page.click_checkout()

    with allure.step("Заполнить форму покупателя и получить итог"):
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_form("Анастасия", "Руденко", "353440")
        total = checkout_page.get_total()

    with allure.step("Закрыть браузер"):
        driver.quit()

    with allure.step("Проверить, что в корзине все выбранные товары"):
        assert cart_items == ITEMS

    with allure.step("Проверить, что итоговая сумма равна $58.29"):
        assert total == "Total: $58.29"
