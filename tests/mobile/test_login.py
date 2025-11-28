import time
import allure

import pytest
from appium.webdriver import webdriver
from appium import webdriver as appium_webdriver
from pages.mobile.android.login_page import LoginPage
from tests.conftest import appium_driver


@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize("username, password, ledgername", [("devuser@lotusinsights.in", "Dev@123", "Balaji Stores")])
def test_successful_login(appium_driver, username, password, ledgername):
    time.sleep(3)
    # Initialize LoginPage
    login_page = LoginPage(appium_driver)

    # Enter valid username and password
    login_page.click_skipButton()
    time.sleep(3)
    login_page.click_get_started_button()
    time.sleep(3)
    login_page.click_signin_button()
    time.sleep(3)
    login_page.enter_username(username)
    time.sleep(5)
    login_page.Click_next()
    time.sleep(3)
    login_page.enter_password(password)
    time.sleep(5)
    login_page.click_login_button()
    time.sleep(5)
    login_page.click_plus_button()
    time.sleep(5)
    login_page.click_ledgers()
    time.sleep(3)
    login_page.click_searchbox_in_createledger(ledgername)
    time.sleep(5)
    # login_page.click_back_in_createledger()
    appium_driver.back()
    time.sleep(5)
    login_page.click_group()
    time.sleep(3)
    login_page.click_loansLibiabity_in_groups()
    time.sleep(3)
    login_page.click_undergroup_dropdown_in_loanslibiality_in_groups()
    time.sleep(2)
    login_page.click_income_undergroup_dropdown_in_loanslibiality_in_groups()
    time.sleep(3)
    appium_driver.back()
    time.sleep(2)
    login_page.click_export_in_loanslibiability_in_groups()
    time.sleep(3)
