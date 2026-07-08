import os

from pages.contactus_page import ContactUsPage


def test_contact_us(driver):

    contact = ContactUsPage(driver)

    contact.open_contactus()

    contact.enter_name("Haritha")

    contact.enter_email("haritha@gmail.com")

    contact.enter_subject("Automation Testing")

    contact.enter_message(
        "Learning Selenium with Python"
    )

    file_path = os.path.abspath("sample.txt")

    contact.upload_file(file_path)

    contact.submit()

    assert "Success!" in \
           contact.get_success_message()