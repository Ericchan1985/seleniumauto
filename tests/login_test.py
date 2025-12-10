# test_login.py

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pages.login_page import LoginPage
from selenium.common.exceptions import NoAlertPresentException


@pytest.fixture
def browser():
    """Set up the WebDriver."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    yield driver
    driver.quit()


@pytest.mark.parametrize("username, password, expected", [
    ("test", "test", "Successful"),  # Valid credentials
    ("user2", "pass2", "Wrong Credentials! Try again!"),  # Invalid credentials
    ("user3", "pass3", "Wrong Credentials! Try again!")  # Invalid credentials
])
def test_login(browser, username, password, expected):
    driver = browser
    driver.get("https://trytestingthis.netlify.app/")

    # Instantiate the LoginPage object
    login_page = LoginPage(driver)

    # Perform login action
    login_page.enter_username(username)
    login_page.enter_password(password)
    login_page.click_login()

    # Handle expected alerts for invalid credentials
    if expected == "Wrong Credentials! Try again!":
        try:
            alert = login_page.wait_for_alert()
            assert alert.text == expected  # Check alert text
            alert.accept()  # Accept the alert
        except NoAlertPresentException:
            pytest.fail("Expected alert was not present.")
    elif expected == "Successful":
        login_page.check_success_message()
        assert "Successful" in driver.page_source