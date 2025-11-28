import pytest
import allure
import time
from pages.desktop.create_ledger_masters import LoginPage
from pages.desktop.create_ledger_masters import CreateLedgerMasters


def highlight_element(browser, locator):
    """Highlights a web element by changing its border and background color."""
    element = browser.find_element(*locator)  # Find the element using the locator
    for _ in range(2):
        # Highlight by changing border and background color
        browser.execute_script(
            "arguments[0].style.border='3px solid red'; arguments[0].style.backgroundColor='yellow';",
            element)
        time.sleep(1)
        # Remove the highlight by resetting styles
        browser.execute_script("arguments[0].style.border=''; arguments[0].style.backgroundColor='';", element)


@allure.severity(allure.severity_level.NORMAL)
# Test case for successful login
# @pytest.mark.parametrize("username, password", [("devuser@lotusinsights.in", "Dev@123")])
# def test_successful_login(browser):
#     # Initialize LoginPage
#     login_page = LoginPage(browser)
#     # Navigate to the login page
#     login_page.enter_username()
#     login_page.click_NextButton()
#     login_page.enter_password()
#     login_page.click_login_button()

@allure.severity(allure.severity_level.CRITICAL)
# @pytest.mark.parametrize("params", Test_parameters)
def test_Masters_in_create_Ledger(browser):
    MastersCreateLedger = CreateLedgerMasters(browser)
    # MastersCreateLedger.parameters()
    allure.attach(browser.get_screenshot_as_png(), name="create ledger main page",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.click_and_select_organisation_drop_down()
    highlight_element(browser, MastersCreateLedger.click_organisation_button_drop_down)
    allure.attach(browser.get_screenshot_as_png(), name="click and select organisation",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.Click_CreateButton_On_MainPage()
    highlight_element(browser, MastersCreateLedger.click_CreateButton_On_MainPage)
    allure.attach(browser.get_screenshot_as_png(), name="clickCreateButtonOnMainPage",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.click_on_new_button_element()
    highlight_element(browser, MastersCreateLedger.click_on_new_button)
    allure.attach(browser.get_screenshot_as_png(), name="click on new button",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.Click_masters_in_create_ledger()
    highlight_element(browser, MastersCreateLedger.click_masters_in_create_ledger)
    allure.attach(browser.get_screenshot_as_png(), name="click on masters",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.Click_on_ledgers_in_masters_in_create_ledger()
    highlight_element(browser, MastersCreateLedger.click_on_ledgers_in_masters_in_create_ledger)
    allure.attach(browser.get_screenshot_as_png(), name="click on ledgers",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.enter_text_in_input_feild()
    allure.attach(browser.get_screenshot_as_png(), name="enter input in ledgers feild",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.empty_value_in_ledger_feild()
    allure.attach(browser.get_screenshot_as_png(), name="empty value in ledgers",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.select_undergroup()
    allure.attach(browser.get_screenshot_as_png(), name="select undergroup",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.click_direct_income_group_in_dropdown()
    allure.attach(browser.get_screenshot_as_png(), name="click indirect group",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.additional_feilds_hidden_button_element()
    MastersCreateLedger.additional_feilds_list_items()
    MastersCreateLedger.click_view_path_locator()
    allure.attach(browser.get_screenshot_as_png(), name="click view path",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.toast_message_for_view_path_without_entering_ledger_name()
    allure.attach(browser.get_screenshot_as_png(),
                  name="toast_message_for_view_path_without_entering_ledger_name_screenshot",
                  attachment_type=allure.attachment_type.PNG)
    # MastersCreateLedger.enter_ledger_name_and_check_view_path()
    # allure.attach(browser.get_screenshot_as_png(),
    #               name="enter_ledger_name_and_check_view_path_screenshot",attachment_type=allure.attachment_type.PNG)
    allure.attach(browser.get_screenshot_as_png(),
                  name="undergroup_and_check_in_view_path_screenshot", attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.check_alias_is_displaying_before_clicking_in_preferences_in_main_page()
    allure.attach(browser.get_screenshot_as_png(),
                  name="check_alias_is_displaying_before_clicking_in_preferences_in_main_page",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.check_description_feild_is_displaying_before_clicking_in_preferences_in_main_page()
    allure.attach(browser.get_screenshot_as_png(),
                  name="check_description_feild_is_displaying_before_clicking_in_preferences_in_main_page",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.click_prefrences_tab()
    MastersCreateLedger.alias_check_box_element_and_description_IEC_code()
    MastersCreateLedger.alias_text_element()
    MastersCreateLedger.description_text_element()
    MastersCreateLedger.IEC_text()
    MastersCreateLedger.check_again_alias_and_description_feilds_displayed_after_preferences_click()
    MastersCreateLedger.description_feild_enter_more_than_100_characters()
    MastersCreateLedger.click_on_features_element()
    MastersCreateLedger.placeholder_of_ledger_currency()
    MastersCreateLedger.ledger_currency_drop_down_default_value()
    MastersCreateLedger.select_currency_in_ledger_dropdown()
    # MastersCreateLedger.maintain_bill_by_bill_check_box()
    # MastersCreateLedger.maintain_bill_by_bill_text_locator()
    MastersCreateLedger.enable_cost_center_check_box()
    MastersCreateLedger.enable_cost_center_text_element()
    # MastersCreateLedger.enable_intrest_calculation()
    # MastersCreateLedger.enable_intrest_calculation_text()
    MastersCreateLedger.Type_of_ledger_drop_down_element()
    MastersCreateLedger.type_of_ledger_drop_down_list_element()
    MastersCreateLedger.Method_of_rounding()
    MastersCreateLedger.Method_of_rounding_list()
    MastersCreateLedger.close_button_in_preferences_element()
    MastersCreateLedger.re_open_and_click_escape_button_to_close()
    MastersCreateLedger.Tax_applicability_button_element()
    MastersCreateLedger.close_and_open_with_alt()
    MastersCreateLedger.reopen_with_alt()
    MastersCreateLedger.tax_applicability_list()
    MastersCreateLedger.GST_toggle_button_locator()
    MastersCreateLedger.name_feild_in_gst_in_tax_applicability_locator()
    MastersCreateLedger.Applicable_from_feild_in_tax_applicability()
    MastersCreateLedger.hsn_code_in_gst_in_tax_applicability_element()
    MastersCreateLedger.taxability_dropdown_in_gst_in_Tax_applicability_locator()
    MastersCreateLedger.taxability_drop_down_list_in_gst_in_tax_applicability()
    MastersCreateLedger.tds_clicking_locator()
    MastersCreateLedger.TDS_toggle_button_locator()
    MastersCreateLedger.Pan_block()
    # MastersCreateLedger.nature_of_payment_drop_down_in_tds_locator()
    # MastersCreateLedger.nature_of_payment_tds_create_new_button()
    # MastersCreateLedger.again_clicking_create_button()
    # MastersCreateLedger.again_click_on_ledgers_tax_applicability()
    # MastersCreateLedger.button_tax_applicability_click()
    MastersCreateLedger.TCS_button_clicking()
    MastersCreateLedger.tcs_toggle_button_locator()
    MastersCreateLedger.check_nature_of_goods_text_element()
    # MastersCreateLedger.tcs_nature_of_goods_drop_down_click_element()
    # MastersCreateLedger.click_on_business_information_element()
    # MastersCreateLedger.close_business_information_tab_element()
    # MastersCreateLedger.click_business_information_tab_with_alt_3()
    # MastersCreateLedger.business_information_main_blocks_list()
    # MastersCreateLedger.click_on_banking_in_business_information()
    # MastersCreateLedger.keyboard_navigation()
    # MastersCreateLedger.name_feild()
    # MastersCreateLedger.Account_number_feild()
    # MastersCreateLedger.bank_name_in_banking_in_business_information()
    # MastersCreateLedger.IFSC_code()
    # MastersCreateLedger.error_alert_message_of_IFSC_code()
    # MastersCreateLedger.swift_code()
    # MastersCreateLedger.special_characters_in_all_scenarios()
    # MastersCreateLedger.click_on_upi_id_list_button_in_banking_business_information()
    # MastersCreateLedger.upi_id_input_box()
    # MastersCreateLedger.beneficiary_code()
    # MastersCreateLedger.click_create_button_again()
    # MastersCreateLedger.click_masters_again()
    # MastersCreateLedger.click_ledgers_again()
    # MastersCreateLedger.click_undergroup_again()
    # MastersCreateLedger.select_direct_income_again()
    # MastersCreateLedger.click_again_on_business_information()
    # MastersCreateLedger.contact_persons_in_banking_in_business_information()
    # MastersCreateLedger.salutation_in_contact_persons_in_banking_business_information()
    # MastersCreateLedger.Enter_full_name()
    # MastersCreateLedger.designation_in_contact_persons_in_banking_in_business_information()
    # MastersCreateLedger.Email_feild_in_contact_persons_in_banking()
    # MastersCreateLedger.mobile_in_contact_persons_in_business_information()
    # MastersCreateLedger.mobile_in_contact_persons_from_12_to_19()
    # MastersCreateLedger.mobile_in_contact_persons_from_12_to_19()
    # MastersCreateLedger.mobile_in_contact_persons_from_20_to_after()
    # MastersCreateLedger.work_phone_in_contact_persons_in_business_information()
    # MastersCreateLedger.work_phone_in_contact_persons_from_12_to_19()
    # MastersCreateLedger.work_phone_in_contact_persons_from_20_to_22()
    # MastersCreateLedger.social_media_in_contact_details_in_business_information_Linked_in()
    # MastersCreateLedger.social_media_in_contact_details_in_business_information_facebook()
    # MastersCreateLedger.twitter_input_feild_in_banking_business_information()
    # MastersCreateLedger.instagram_input_feild_in_banking_in_business_information()
    MastersCreateLedger.again_close_the_tax_applicability()
    MastersCreateLedger.click_on_opening_bal_element_locator()
    MastersCreateLedger.close_and_reopen_with_alt()
    MastersCreateLedger.open_balance_value_input_feild_element()
    MastersCreateLedger.remaining_values_for_opening_balance_input()
    MastersCreateLedger.opening_balance_input_value_unit_value()
    MastersCreateLedger.list_of_unit_values_elements()
    MastersCreateLedger.Bill_wise_break_up_text_and_below_text()
    MastersCreateLedger.date_feild_in_bill_wise_break_up_table()
    MastersCreateLedger.name_feild_in_bill_wise_break_up_table_locator()
    MastersCreateLedger.Due_date_input_feild_in_bill_wise_break_up()
    MastersCreateLedger.vertical_scroller_based_on_element()
    MastersCreateLedger.Amount_input_feild_in_bill_wise_break_up()
    MastersCreateLedger.wrong_input_in_Amount1()
    MastersCreateLedger.wrong_input2_in_Amount_feild()
    MastersCreateLedger.negative_value_in_Amount_feild()
    MastersCreateLedger.error_for_empty_value()
    MastersCreateLedger.cr_dr_selection_slab_wise_details_element()
    MastersCreateLedger.list_of_cr_dr_elements_in_slab_wise_rates()
    MastersCreateLedger.Add_button_in_bill_wise_for_new_feild_element()
    MastersCreateLedger.delete_button_in_bill_wise_break_up()
    MastersCreateLedger.bill_wise_break_up_logic_dr()
    MastersCreateLedger.bill_wise_details_logic_for_dr_mismatched_text()
    MastersCreateLedger.close_button_in_opening_balance_locator()
    MastersCreateLedger.close_and_reopen_with_alt_3()
    MastersCreateLedger.attachments_text_locator()
    MastersCreateLedger.click_attachments_button()
