import pytest

from pages.home_page import HomePage
from pages.login_page import LoginPage
from testdata.login_data import *


def test_valid_login(driver):

    home = HomePage(driver)
    login = LoginPage(driver)

    home.open_login_page()

    login.login(
        VALID_EMAIL,
        VALID_PASSWORD
    )

    assert "Logged in as" in login.get_logged_user()


@pytest.mark.parametrize(
    "email,password",
    [
        ("wrong1@gmail.com", "abc"),
        ("wrong2@gmail.com", "xyz")
    ]
)
def test_invalid_login(driver, email, password):

    home = HomePage(driver)
    login = LoginPage(driver)

    home.open_login_page()

    login.login(email, password)

    assert "incorrect" in login.get_error_message()