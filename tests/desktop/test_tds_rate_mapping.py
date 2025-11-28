import allure
import pytest

from pages.desktop.Tds_rate_mapping import Tds_rate_mapping
from pages.desktop.Tds_rate_mapping import LoginPage


@pytest.mark.parametrize("username, password", [("devuser@lotusinsights.in", "Dev@123")])
def test_successful_login(browser, username, password):
    # Initialize LoginPage
    login_page = LoginPage(browser)
    # time.sleep(5)
    # self.driver.maximize_window()  # This line maximizes the browser window
    # time.sleep(5)

    login_page.enter_username(username)
    allure.attach(browser.get_screenshot_as_png(), name="username feild",
                  attachment_type=allure.attachment_type.PNG)
    login_page.click_NextButton()
    allure.attach(browser.get_screenshot_as_png(), name="click Next button in LogIn",
                  attachment_type=allure.attachment_type.PNG)
    login_page.enter_password(password)
    allure.attach(browser.get_screenshot_as_png(), name="Enter password",
                  attachment_type=allure.attachment_type.PNG)
    login_page.click_login_button()
    allure.attach(browser.get_screenshot_as_png(), name="After Entering user name and password",
                  attachment_type=allure.attachment_type.PNG)


def test_tds_rate_mapping(browser):
    Tds_rate_mapping_variable = Tds_rate_mapping(browser)

    Tds_rate_mapping_variable.print_toast_message_after_sign_in()
    allure.attach(browser.get_screenshot_as_png(), name="print_toast_message_after_sign_in",
                  attachment_type=allure.attachment_type.PNG)
    Tds_rate_mapping_variable.click_on_main_drop_down()
    Tds_rate_mapping_variable.select_organisation_in_drop_down()
    Tds_rate_mapping_variable.click_on_create_button()
    Tds_rate_mapping_variable.click_on_new_button()
    Tds_rate_mapping_variable.click_on_statutory()
    Tds_rate_mapping_variable.click_on_tds_button()
    Tds_rate_mapping_variable.search_box()
    Tds_rate_mapping_variable.check_dropdown_to_get_list_from_ledgers_list()
    Tds_rate_mapping_variable.tds_list_with_nature_of_payment()
