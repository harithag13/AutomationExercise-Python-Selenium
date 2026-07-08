from selenium.webdriver.common.by import By
from utilities.base_page import BasePage


class ContactUsPage(BasePage):

    contact_us = (
        By.LINK_TEXT,
        "Contact us"
    )

    name = (
        By.NAME,
        "name"
    )

    email = (
        By.NAME,
        "email"
    )

    subject = (
        By.NAME,
        "subject"
    )

    message = (
        By.ID,
        "message"
    )

    upload_file_locator = (
        By.NAME,
        "upload_file"
    )

    submit_button = (
        By.NAME,
        "submit"
    )

    success_message = (
        By.XPATH,
        "//div[@class='status alert alert-success']"
    )

    def open_contactus(self):
        self.click(self.contact_us)

    def enter_name(self, value):
        self.enter_text(self.name, value)

    def enter_email(self, value):
        self.enter_text(self.email, value)

    def enter_subject(self, value):
        self.enter_text(self.subject, value)

    def enter_message(self, value):
        self.enter_text(self.message, value)

    def upload_file(self, filepath):
        self.driver.find_element(
            *self.upload_file_locator
        ).send_keys(filepath)

    def submit(self):
        self.click(self.submit_button)

        alert = self.driver.switch_to.alert
        alert.accept()

    def get_success_message(self):
        return self.get_text(
            self.success_message
        )