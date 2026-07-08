from selenium.webdriver.common.by import By
from utilities.base_page import BasePage


class HomePage(BasePage):

    signup_login = (
        By.LINK_TEXT,
        "Signup / Login"
    )

    def open_login_page(self):

        self.click(self.signup_login)