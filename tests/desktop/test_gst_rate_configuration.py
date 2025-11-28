import allure
import pytest

from pages.desktop.gst_rate_configuration import Gst_rate_configuration
from pages.desktop.gst_rate_configuration import LoginPage


@pytest.mark.parametrize("username, password", [("devuser@lotusinsights.in", "Dev@123")])
def test_successful_login(browser, username, password, ss_before_after):
    # Initialize LoginPage

    login_page = LoginPage(browser)

    login_page.enter_username(username)
    login_page.click_NextButton()
    login_page.enter_password(password)
    login_page.click_login_button()


# @pytest.mark.parametrize("username, password", [("devuser@lotusinsights.in", "Dev@123")])
def test_gst_rate_configuration(browser):
    gst_rate_configuration = Gst_rate_configuration(browser)

    gst_rate_configuration.print_toast_message_after_sign_in()
    allure.attach(browser.get_screenshot_as_png(), name="print_toast_message_after_sign_in",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.click_on_main_drop_down()
    allure.attach(browser.get_screenshot_as_png(), name="click_on_main_drop_down",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.Select_new_org_drop_down()
    allure.attach(browser.get_screenshot_as_png(), name="Select_new_org_drop_down",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.Click_on_create_button()
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_create_button",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.Click_on_new_button_in_create_button_element()
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_new_button_in_create_button",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.Click_on_statutory()
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_statutory_button",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.click_on_gst_rate_configuration_button()
    allure.attach(browser.get_screenshot_as_png(), name="gst_configuration_button",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.search_button_in_Gst_rate_configuration()
    allure.attach(browser.get_screenshot_as_png(), name="search_button_in_Gst_rate_configuration",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.Click_on_revise_rate_locator()
    allure.attach(browser.get_screenshot_as_png(), name="click_on_create_category",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.check_applicable_from_element()
    allure.attach(browser.get_screenshot_as_png(), name="check_applicable_from",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.check_applicable_to()
    allure.attach(browser.get_screenshot_as_png(), name="check_applicable_to",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.HSN_SAC_code_input_box_check()
    allure.attach(browser.get_screenshot_as_png(), name="HSN_SAC_code_input_box_check",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.check_description_input_feild_locator()
    allure.attach(browser.get_screenshot_as_png(), name="check_description_input_feild_locator",
                  attachment_type=allure.attachment_type.PNG)
    # gst_rate_configuration.not_applicable_and_exempt()
    gst_rate_configuration.reserve_charge_applicability_button()
    allure.attach(browser.get_screenshot_as_png(), name="reserve_charge_applicability_button",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.check_ineligible_for_input_credit()
    allure.attach(browser.get_screenshot_as_png(), name="check_ineligible_for_input_credit",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.check_calculation_type_on_value_button_locator()
    allure.attach(browser.get_screenshot_as_png(), name="check_calculation_type_on_value_button_locator",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.slab_rates_feild()
    allure.attach(browser.get_screenshot_as_png(), name="slab_rates_feild",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.check_boxes_of_slab_rates()
    allure.attach(browser.get_screenshot_as_png(), name="check_boxes_of_slab_rates",
                  attachment_type=allure.attachment_type.PNG)
    gst_rate_configuration.check_Taxability_and_all_check_boxes_in_slab_rates()
    allure.attach(browser.get_screenshot_as_png(), name="check_Taxability_and_all_check_boxes_in_slab_rates",
                  attachment_type=allure.attachment_type.PNG)
