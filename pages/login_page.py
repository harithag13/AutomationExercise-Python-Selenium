from selenium.webdriver.common.by import By
from utilities.base_page import BasePage


class LoginPage(BasePage):

#valid login
    email = (
        By.CSS_SELECTOR,
        "input[data-qa='login-email']"
    )

    password = (
        By.CSS_SELECTOR,
        "input[data-qa='login-password']"
    )

    login_button = (
        By.CSS_SELECTOR,
        "button[data-qa='login-button']"
    )

    logged_user = (
        By.XPATH,
        "//a[contains(text(),'Logged in as')]"
    )

# Invalid Login
    error_message = (
        By.XPATH,
        "//p[contains(text(),'incorrect')]"
    )

    def login(self, email, password):

        self.enter_text(self.email, email)

        self.enter_text(self.password, password)

        self.click(self.login_button)

    def get_logged_user(self):

        return self.get_text(self.logged_user)

    def get_error_message(self):
        return self.get_text(
            self.error_message
        )