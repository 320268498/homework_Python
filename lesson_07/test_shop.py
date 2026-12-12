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


def test_shop_total():
    driver = webdriver.Firefox()

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    main_page = MainPage(driver)
    for item in ITEMS:
        main_page.add_to_cart(item)
    main_page.go_to_cart()

    cart_page = CartPage(driver)
    cart_items = cart_page.get_items()
    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_form("Анастасия", "Руденко", "353440")
    total = checkout_page.get_total()

    driver.quit()

    assert cart_items == ITEMS
    assert total == "Total: $58.29"
