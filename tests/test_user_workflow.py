from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage

from testdata.login_data import (
    VALID_EMAIL,
    VALID_PASSWORD
)


def test_user_workflow(driver):

    home = HomePage(driver)

    login = LoginPage(driver)

    products = ProductsPage(driver)

    home.open_login_page()

    login.login(
        VALID_EMAIL,
        VALID_PASSWORD
    )

    products.open_products()

    products.view_first_product()

    products.add_to_cart()

    products.open_cart()

    assert "Shopping Cart" in driver.page_source

    products.logout()

    assert "Login" in driver.page_source