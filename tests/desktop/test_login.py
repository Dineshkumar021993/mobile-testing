import time

from pages.desktop.login_page import LoginPage
import pytest

# Your login page URL
LOGIN_PAGE_URL = "https://kitaabdev.finsights.biz/#/login"


# Test case for successful login
@pytest.mark.parametrize("username, password", [("devuser@lotusinsights.in", "Dev@123")])
def test_successful_login(browser, username, password):
    # Initialize LoginPage

    login_page = LoginPage(browser)

    # Navigate to the login page
    browser.get(LOGIN_PAGE_URL)

    # Enter valid username and password
    login_page.enter_username(username)
    login_page.click_NextButton()
    login_page.enter_password(password)
    login_page.click_login_button()


# Test case for failed login
@pytest.mark.xfail
@pytest.mark.parametrize("username, password", [("devuser@lotusinsight.com", "dev@123")])
def test_failed_invalid_username_with_InvalidPassword(browser, username, password):
    # Initialize LoginPage
    login_page = LoginPage(browser)

    # Navigate to the login page
    browser.get(LOGIN_PAGE_URL)

    # Enter invalid username and password
    login_page.enter_username(username)
    login_page.click_NextButton()
    login_page.enter_password(password)
    login_page.click_login_button()


@pytest.mark.xfail
@pytest.mark.parametrize("username, password", [("devuser@lotusinsights.in", "dev@123")])
def test_failed_with_validUsername_invalid_password(browser, username, password):
    # Initialize LoginPage
    login_page = LoginPage(browser)

    # Navigate to the login page
    browser.get(LOGIN_PAGE_URL)

    # Enter invalid username and password
    login_page.enter_username(username)
    login_page.click_NextButton()
    login_page.enter_password(password)
    login_page.click_login_button()


@pytest.mark.xfail
@pytest.mark.parametrize("username, password", [("devuser@ltusinsight.in", "Dev@123")])
def test_failed_invalid_UserName_with_validPassword(browser, username, password):
    # Initialize LoginPage
    login_page = LoginPage(browser)

    # Navigate to the login page
    browser.get(LOGIN_PAGE_URL)

    # Enter invalid username and password
    login_page.enter_username(username)
    login_page.click_NextButton()
    login_page.enter_password(password)
    login_page.click_login_button()

    browser.close()
