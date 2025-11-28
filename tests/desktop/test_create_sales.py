import time
import allure
import pytest

from pages.desktop.createSales import Create_sales_in_Voucher
from pages.desktop.createSales import LoginPage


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


# @pytest.mark.parametrize("Entrydate,",
#                          [( "19/12/2024")])
def test_click_on_groups(browser):
    createonsalesvoucher = Create_sales_in_Voucher(browser)

    createonsalesvoucher.print_toast_message_after_sign_in()
    allure.attach(browser.get_screenshot_as_png(), name="print_toast_message_after_sign_in",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.click_on_main_drop_down()
    allure.attach(browser.get_screenshot_as_png(), name="click_on_main_drop_down",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.Select_new_org_drop_down()
    allure.attach(browser.get_screenshot_as_png(), name="Select_new_org_drop_down",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.Click_on_create_button()
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_create_button",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.Click_on_Accounting_vouchers()
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_Accounting_vouchers",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.Click_on_sales_button_in_Accounting_vouchers()
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_sales_button_in_Accounting_vouchers",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.Create_new_sales_name_locator()
    allure.attach(browser.get_screenshot_as_png(), name="create new voucher type",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.click_create_voucher_type_new_button_for_new_voucher_type()
    allure.attach(browser.get_screenshot_as_png(), name="create new voucher type_button",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.check_GST_Toggle_button()
    allure.attach(browser.get_screenshot_as_png(), name="check GST Toggle position",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.check_voucher_default_value()
    allure.attach(browser.get_screenshot_as_png(), name="check voucher type for empty feild",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.error_message_for_wrong_value()
    allure.attach(browser.get_screenshot_as_png(), name="error_message_for_wrong_value",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.check_entry_date_input_box()
    allure.attach(browser.get_screenshot_as_png(), name="check_entry_date_input_box",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.customer_details_drop_down()
    allure.attach(browser.get_screenshot_as_png(), name="customer_details_drop_down",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.check_dr_cr_text_in_customer_details_block()
    allure.attach(browser.get_screenshot_as_png(), name="check_dr_cr_text_in_customer_details_block",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.check_tool_tip_in_customer_details_block()
    allure.attach(browser.get_screenshot_as_png(), name="check_tool_tip_in_customer_details_block",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.click_Enter_More_Details_button_customer_details()
    allure.attach(browser.get_screenshot_as_png(), name="click_Enter_More_Details_button_customer_details",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.Due_Date_input_box_inside_popup()
    allure.attach(browser.get_screenshot_as_png(), name="Due_Date_input_box_inside_popup",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.click_on_place_of_supply_dropdown_in_Enter_More_details_in_customer_details()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click_on_place_of_supply_dropdown_in_Enter_More_details_in_customer_details",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.default_voucher_date_dropdown_in_preferences()
    allure.attach(browser.get_screenshot_as_png(), name="default_voucher_date_dropdown_in_preferences",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.click_default_date_dropdown_element()
    allure.attach(browser.get_screenshot_as_png(), name="click_default_date_dropdown_element",
                  attachment_type=allure.attachment_type.PNG)
    createonsalesvoucher.click_on_close_and_X_button()
    allure.attach(browser.get_screenshot_as_png(), name="click_on_close_and_X_button",
                  attachment_type=allure.attachment_type.PNG)
