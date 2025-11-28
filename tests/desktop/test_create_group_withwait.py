import inspect
import time
import allure
import pytest

from pages.desktop.create_group_withwait import Create_group
from pages.desktop.create_group_withwait import LoginPage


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


@pytest.mark.parametrize("undergroupempty, wrongdate,correctdatebutnotpriortobooksbeginingfrom,",
                         [(" pratice test", "10/22/1993", "10/10/1993")])
def test_click_on_groups(browser, undergroupempty, wrongdate, correctdatebutnotpriortobooksbeginingfrom):
    createongroups = Create_group(browser)

    createongroups.print_toast_message_after_sign_in()
    allure.attach(browser.get_screenshot_as_png(), name="print_toast_message_after_sign_in",
                  attachment_type=allure.attachment_type.PNG)
    createongroups.click_on_main_drop_down()
    allure.attach(browser.get_screenshot_as_png(), name="click_on_main_drop_down",
                  attachment_type=allure.attachment_type.PNG)
    createongroups.Select_new_org_drop_down()
    allure.attach(browser.get_screenshot_as_png(), name="Select_new_org_drop_down",
                  attachment_type=allure.attachment_type.PNG)
    createongroups.Click_on_create_button()
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_create_button",
                  attachment_type=allure.attachment_type.PNG)
    createongroups.Click_on_masters()
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_masters",
                  attachment_type=allure.attachment_type.PNG)
    createongroups.Click_on_groups_button()
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_groups_button",
                  attachment_type=allure.attachment_type.PNG)
    createongroups.Check_mandatory_star_in_dropdown()
    allure.attach(browser.get_screenshot_as_png(), name="Check_mandatory_star_in_dropdown",
                  attachment_type=allure.attachment_type.PNG)
    createongroups.Check_place_holder_in_group_name()
    allure.attach(browser.get_screenshot_as_png(), name="Check_place_holder_in_group_name",
                  attachment_type=allure.attachment_type.PNG)
    createongroups.check_alpha_numeric_special_allowed()
    allure.attach(browser.get_screenshot_as_png(), name="check_alpha_numeric_special_allowed",
                  attachment_type=allure.attachment_type.PNG)

    # createongroups.check_validation_message_error(empty)
    # createongroups.check_key_board_navigation_in_group_name()
    createongroups.Get_place_holder_in_undergroup_dropdown_element()
    allure.attach(browser.get_screenshot_as_png(), name="Get_place_holder_in_undergroup_dropdown_element",
                  attachment_type=allure.attachment_type.PNG)
    createongroups.check_error_message_in_dropdown(undergroupempty)
    allure.attach(browser.get_screenshot_as_png(), name="check_error_message_in_dropdown",
                  attachment_type=allure.attachment_type.PNG)
    createongroups.check_all_drown_elements_list_with_frd_element()
    allure.attach(browser.get_screenshot_as_png(), name="check_all_drown_elements_list_with_frd_element",
                  attachment_type=allure.attachment_type.PNG)
    createongroups.Click_on_configurations()
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_configurations",
                  attachment_type=allure.attachment_type.PNG)

    createongroups.Click_on_statutory()
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_statutory",
                  attachment_type=allure.attachment_type.PNG)
    createongroups.Tax_history_button_in_GST()
    allure.attach(browser.get_screenshot_as_png(), name="Tax_history_button_in_GST",
                  attachment_type=allure.attachment_type.PNG)
    createongroups.check_error_message_in_Tax_History_in_ApplicableFrom_Feild(wrongdate,
                                                                              correctdatebutnotpriortobooksbeginingfrom)
    allure.attach(browser.get_screenshot_as_png(), name="check_error_message_in_Tax_History_in_ApplicableFrom_Feild",
                  attachment_type=allure.attachment_type.PNG)
    createongroups.taxability_dropdown()
    allure.attach(browser.get_screenshot_as_png(), name="taxability_dropdown",
                  attachment_type=allure.attachment_type.PNG)
    browser.close()

