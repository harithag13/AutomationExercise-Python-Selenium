from selenium.webdriver.common.by import By
from utilities.base_page import BasePage


class ProductsPage(BasePage):

    products_link = (
        By.XPATH,
        "//a[@href='/products']"
    )

    first_view_product = (
        By.XPATH,
        "(//a[contains(text(),'View Product')])[1]"
    )

    add_to_cart_button = (
        By.XPATH,
        "//button[@type='button']"
    )

    view_cart = (
        By.XPATH,
        "//u[contains(text(),'View Cart')]"
    )

    logout_button = (
        By.XPATH,
        "//a[contains(text(),'Logout')]"
    )

    def open_products(self):
        self.click(self.products_link)

    def view_first_product(self):
        self.click(self.first_view_product)

    def add_to_cart(self):
        self.click(self.add_to_cart_button)

    def open_cart(self):
        self.click(self.view_cart)

    def logout(self):
        self.click(self.logout_button)
