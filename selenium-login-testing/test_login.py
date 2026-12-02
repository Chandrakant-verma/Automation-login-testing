import pytest
from selenium import webdriver
from login_page import LoginPage


@pytest.fixture
def driver():

    browser = webdriver.Chrome()
    browser.maximize_window()

    try:
        yield browser
    finally:
        browser.quit()


def test_valid_login(driver):

    page = LoginPage(driver)
    page.open()

    page.login(
        "tomsmith",
        "SuperSecretPassword!"
    )

    assert "You logged into a secure area!" in page.get_message()
    assert "/secure" in driver.current_url


@pytest.mark.parametrize(
    "username,password,expected",
    [
        (
            "wronguser",
            "SuperSecretPassword!",
            "Your username is invalid!"
        ),
        (
            "tomsmith",
            "wrongpassword",
            "Your password is invalid!"
        ),
        (
            "",
            "SuperSecretPassword!",
            "Your username is invalid!"
        ),
        (
            "tomsmith",
            "",
            "Your password is invalid!"
        ),
        (
            "",
            "",
            "Your username is invalid!"
        )
    ]
)
def test_invalid_login(driver, username, password, expected):

    page = LoginPage(driver)
    page.open()

    page.login(username, password)

    assert expected in page.get_message()
    assert "/login" in driver.current_url


def test_logout(driver):

    page = LoginPage(driver)
    page.open()

    page.login(
        "tomsmith",
        "SuperSecretPassword!"
    )

    assert "/secure" in driver.current_url

    page.logout()

    assert "You logged out" in page.get_message()
    assert "/login" in driver.current_url