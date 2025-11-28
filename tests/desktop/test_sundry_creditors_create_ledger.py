import allure
import time

from pages.desktop.New_sundry_creditors_create_ledger import LoginPage, CreateLedgersMainPage, \
    AdditionalDetailsPreferences, TaxApplicabilityTds, TaxApplicabilityTcsMsme, business_information, \
    BusinessInformationShippingDetailsAddress, BusinessInformationBanking, ContactPersons, OpeningBalance, Attachments


def test_successful_login(browser):
    # Initialize LoginPage
    login_page = LoginPage(browser)
    # Navigate to the login page

    login_page.enter_username()
    login_page.click_NextButton()
    login_page.enter_password()
    login_page.click_login_button()
    # sample
    # Create_ledger = CreateLedgersMainPage(browser)
    # Create_ledger.click_and_select_organisation_drop_down()
    # Create_ledger.Click_CreateButton_On_MainPage()
    # Create_ledger.Click_masters_in_create_ledger()
    # Create_ledger.Click_ledgers_button()
    # Create_ledger.select_sundry_creditors_under_group()
    # sample
    # keep_screen_active()


def test_create_ledger_main_page(browser):
    Create_ledger_Sundry_creditors_main_page = CreateLedgersMainPage(browser)
    Create_ledger_Sundry_creditors_main_page.click_and_select_organisation_drop_down()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(), name="click on organisation dropdown",
                  attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.Click_CreateButton_On_MainPage()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(), name="click on create button",
                  attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.Click_masters_in_create_ledger()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(), name="click on masters button",
                  attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.Click_ledgers_button()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(), name="click on ledgers button",
                  attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.ledger_name_input_feild_placeholder()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(), name="ledger name placeholder",
                  attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.ledger_name_input_feild_emptyfeild_error()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(), name="error msg for empty name ledger feild",
                  attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.special_alphanumeric_and_duplicate_entry_checking()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(), name="Ledger feild special characters and duplicate entry",
                  attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.check_create_button_available_in_undergroup_drop_down()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(), name="click create button after redirection from create group page",
                  attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.reclick_on_create_to_return_to_main_page()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="click masters,ledgers button after redirection from create group page",
                  attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.unclick_alias_check_box()

    Create_ledger_Sundry_creditors_main_page.under_group_placeholder_empty_message_error()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="error msg for empty under group", attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.select_sundry_creditors_under_group()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="select under group", attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.click_on_view_path_with_empty_ledger_name()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on view path with empty ledger name and check toast msg",
                  attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.click_view_path_with_ledger_name()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on view path with  ledger name and check view path",
                  attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.check_registration_type()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="check registration type", attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.Gst_in_input_feild_in_main_page()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="Enter gst in input feild", attachment_type=allure.attachment_type.PNG)
    # Create_ledger_Sundry_creditors_main_page.check_view_details()
    Create_ledger_Sundry_creditors_main_page.check_wrong_GST_In_input_feild()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="Enter wrong gst in input feild", attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.whether_assessee_of_other_territory_check_box()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on whether assessee check-box", attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.whether_transporter_id_check_box_and_respective_input_feild()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on whether transporter-id check-box", attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.check_gst_in_same_value_returns_in_transporter_id()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="check all values in transporter-id", attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.pan_feild_in_main_page()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="pan feild", attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.Tan_feild_in_main_page()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="tan feild", attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.check_alias_description_iec_code_displayed()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="click alias,description,iec code", attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.check_alias_feild()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="alias feild", attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.description_feild()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="description feild", attachment_type=allure.attachment_type.PNG)

    Create_ledger_Sundry_creditors_main_page.iec_code_input_feild_locator()
    time.sleep(1)
    allure.attach(browser.get_screenshot_as_png(),
                  name="iec feild", attachment_type=allure.attachment_type.PNG)


def test_additional_details_preferences(browser):
    AdditionalDetails_preferences_sundry_creditors = AdditionalDetailsPreferences(browser)
    AdditionalDetails_preferences_sundry_creditors.additional_details_side_icon_element()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on hidden icon", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_preferences_sundry_creditors.when_icon_in_hidden_stage_check_preferences_element()
    allure.attach(browser.get_screenshot_as_png(),
                  name="mouse on preferences when hidden icon is in clicked stage",
                  attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_preferences_sundry_creditors.reclick_hidden_icon_button()
    allure.attach(browser.get_screenshot_as_png(),
                  name="reclick on hidden icon", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_preferences_sundry_creditors.click_preferences_tab_with_Alt_and_preferences_button()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on preferences", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_preferences_sundry_creditors.alias_text_in_feilds_in_preferences()
    allure.attach(browser.get_screenshot_as_png(),
                  name="alias text", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_preferences_sundry_creditors.provide_description_text_in_feilds_preferences()
    allure.attach(browser.get_screenshot_as_png(),
                  name="description text", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_preferences_sundry_creditors.provide_IEC_code_text_element()
    allure.attach(browser.get_screenshot_as_png(),
                  name="iec code text", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_preferences_sundry_creditors.click_on_features()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on features", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_preferences_sundry_creditors.default_credit_period_input_feild()
    allure.attach(browser.get_screenshot_as_png(),
                  name="default credit period input feild", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_preferences_sundry_creditors.default_credit_limit_in_features_in_preferences()
    allure.attach(browser.get_screenshot_as_png(),
                  name="credit limit input feild", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_preferences_sundry_creditors.click_enable_cost_center_check_box_and_text()
    allure.attach(browser.get_screenshot_as_png(),
                  name="enable cost center", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_preferences_sundry_creditors.enable_intrest_calculation_check_box_and_text()
    allure.attach(browser.get_screenshot_as_png(),
                  name="enable intrest calculation", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_preferences_sundry_creditors.price_list_default_value()
    allure.attach(browser.get_screenshot_as_png(),
                  name="price list drop down", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_preferences_sundry_creditors.reclick_on_create_masters_ledgers_button()
    allure.attach(browser.get_screenshot_as_png(),
                  name="create masters,ledgers", attachment_type=allure.attachment_type.PNG)


def test_tax_applicability_tds(browser):
    AdditionalDetails_tax_applicability_tds_sundry_creditors = TaxApplicabilityTds(browser)
    AdditionalDetails_tax_applicability_tds_sundry_creditors.reenter_gst_in_no()
    allure.attach(browser.get_screenshot_as_png(),
                  name="Reenter GST no. to check pan", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tds_sundry_creditors.pan_attribute_value()
    allure.attach(browser.get_screenshot_as_png(),
                  name="pan feild", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tds_sundry_creditors.click_on_tax_applicability()
    allure.attach(browser.get_screenshot_as_png(),
                  name="Again click on tax applicability", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tds_sundry_creditors.check_toggle_button()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click tds toggle button", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tds_sundry_creditors.pan_input_feild()
    allure.attach(browser.get_screenshot_as_png(),
                  name="pan feild", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tds_sundry_creditors.resendential_status_drop_down_locator()
    allure.attach(browser.get_screenshot_as_png(),
                  name="resendential drop down", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tds_sundry_creditors.tds_deduction_preference()
    allure.attach(browser.get_screenshot_as_png(),
                  name="tds deduction preference", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tds_sundry_creditors.Ignore_tds_threshold_limit_check_box()
    allure.attach(browser.get_screenshot_as_png(),
                  name="Ignore tds check box", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tds_sundry_creditors.Lower_deduction_details()
    allure.attach(browser.get_screenshot_as_png(),
                  name="lower deduction details", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tds_sundry_creditors.reclick_on_create_masters_ledgers_button_element()
    allure.attach(browser.get_screenshot_as_png(),
                  name="reclick on masters,ledgers", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tds_sundry_creditors.click_on_provision()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on provision", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tds_sundry_creditors.certificate_details()
    allure.attach(browser.get_screenshot_as_png(),
                  name="certificate details", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tds_sundry_creditors.applicable_from_in_tds()
    allure.attach(browser.get_screenshot_as_png(),
                  name="applicable from date", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tds_sundry_creditors.applicable_to_date()
    allure.attach(browser.get_screenshot_as_png(),
                  name="applicable to date", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tds_sundry_creditors.tcs_input_feild()
    allure.attach(browser.get_screenshot_as_png(),
                  name="tcs input feild", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tds_sundry_creditors.click_on_add_record_in_lower_deduction_details_in_tcs()
    allure.attach(browser.get_screenshot_as_png(),
                  name="add record,key board navigation,delete", attachment_type=allure.attachment_type.PNG)


def test_tax_applicability_tcs_msme(browser):
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors = TaxApplicabilityTcsMsme(browser)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.reenter_gst_in_no()
    allure.attach(browser.get_screenshot_as_png(),
                  name="reenter gst no. for tcs", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.pan_attribute_value()
    allure.attach(browser.get_screenshot_as_png(),
                  name="get pan value to compare with gstin no.", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.click_on_tax_applicability()
    allure.attach(browser.get_screenshot_as_png(),
                  name="reclick on tax applicability", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.check_toggle_button()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click pan toggle button in tcs", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.pan_input_feild()
    allure.attach(browser.get_screenshot_as_png(),
                  name="pan input feild", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.resendential_status_drop_down_locator()
    allure.attach(browser.get_screenshot_as_png(),
                  name="resendential status dropdown in tcs", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.tds_deduction_preference()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on tds deduction preference", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.Ignore_tds_threshold_limit_check_box()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on ignore tds threshold limit check box", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.Lower_rate_of_collection()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on lower rate of collection", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.reclick_on_create_masters_ledgers_button_element()
    allure.attach(browser.get_screenshot_as_png(),
                  name="reclick on create button", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.click_on_provision()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on provision", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.certificate_details()
    allure.attach(browser.get_screenshot_as_png(),
                  name="certificate details screenshots", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.applicable_from_in_tds()
    allure.attach(browser.get_screenshot_as_png(),
                  name="applicable from", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.applicable_to_date()
    allure.attach(browser.get_screenshot_as_png(),
                  name="applicable to", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.tcs_input_feild()
    allure.attach(browser.get_screenshot_as_png(),
                  name="tcs input feild", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.click_on_add_record_in_lower_deduction_details_in_tcs()
    allure.attach(browser.get_screenshot_as_png(),
                  name="add record,key board navigation,delete in tcs", attachment_type=allure.attachment_type.PNG)
    AdditionalDetails_tax_applicability_tcs_msme_sundry_creditors.msme()
    allure.attach(browser.get_screenshot_as_png(),
                  name="msme", attachment_type=allure.attachment_type.PNG)


def test_business_information(browser):
    Business_information_sundry_creditors = business_information(browser)
    Business_information_sundry_creditors.check_hidden_icon()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click hidden icon", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.click_on_business_information()
    allure.attach(browser.get_screenshot_as_png(),
                  name="mouse hover to business information", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.close_business_information_and_open_with_alt_b()
    allure.attach(browser.get_screenshot_as_png(),
                  name="open with alt", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.main_heading_list_in_business_information()
    allure.attach(browser.get_screenshot_as_png(),
                  name="list of headings in business information", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.click_on_billing_address_in_Address()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on billing details", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.name_input_feild()
    allure.attach(browser.get_screenshot_as_png(),
                  name="name feild", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.country_feild_in_billing_details()
    allure.attach(browser.get_screenshot_as_png(),
                  name="country feild", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.state_drop_down()
    allure.attach(browser.get_screenshot_as_png(),
                  name="state drop down", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.city_input_feild()
    allure.attach(browser.get_screenshot_as_png(),
                  name="city input feild", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.pincode_in_Address()
    allure.attach(browser.get_screenshot_as_png(),
                  name="pincode input feild", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.Address_line_1_in_address()
    allure.attach(browser.get_screenshot_as_png(),
                  name="address line1 input feild", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.address_line_2()
    allure.attach(browser.get_screenshot_as_png(),
                  name="address line2 input feild", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.contact_persons_in_Address()
    allure.attach(browser.get_screenshot_as_png(),
                  name="contact persons", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.GST_IN_display()
    allure.attach(browser.get_screenshot_as_png(),
                  name="gstin display", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.GST_IN_error_messages()
    allure.attach(browser.get_screenshot_as_png(),
                  name="wrong gstin error msg", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.click_on_copy_to_shipping_address()
    allure.attach(browser.get_screenshot_as_png(),
                  name="copy to shipping address", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.check_default_tag_edit_delete_in_saved_details()
    allure.attach(browser.get_screenshot_as_png(),
                  name="delete tag", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.Edit_button_in_after_saving()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on edit", attachment_type=allure.attachment_type.PNG)
    Business_information_sundry_creditors.change_another_saved_value_to_default_by_clicking_mark_as_default()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click mark as default", attachment_type=allure.attachment_type.PNG)


def test_business_information_shipping_details_Address(browser):
    Business_information_Shipping_details_address_sundry_creditors = BusinessInformationShippingDetailsAddress(browser)
    # sample
    # business_information_billing_address = business_information(browser)
    # business_information_billing_address.click_on_business_information()
    # sample
    Business_information_Shipping_details_address_sundry_creditors.click_on_Add_shipping_details()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on add shipping address", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.name_feild_in_shipping_details()
    allure.attach(browser.get_screenshot_as_png(),
                  name="name feild in input feild", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.country_feild_in_shipping_details()
    allure.attach(browser.get_screenshot_as_png(),
                  name="country feild", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.state_drop_down_click_shipping_details()
    allure.attach(browser.get_screenshot_as_png(),
                  name="state dropdown", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.city_input_feild_in_shipping_address()
    allure.attach(browser.get_screenshot_as_png(),
                  name="city input feild", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.pincode_in_Address_in_shipping_address()
    allure.attach(browser.get_screenshot_as_png(),
                  name="pincode input feild", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.Address_line_1_in_address_shipping_address()
    allure.attach(browser.get_screenshot_as_png(),
                  name="address line1 input feild", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.address_line_2_shipping_address()
    allure.attach(browser.get_screenshot_as_png(),
                  name="address line2 input feild", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.contact_persons_in_shipping_Address()
    allure.attach(browser.get_screenshot_as_png(),
                  name="contact persons", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.GST_IN_display_shipping_addresss()
    allure.attach(browser.get_screenshot_as_png(),
                  name="gst in display", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.GST_IN_error_messages_in_shipping_address()
    allure.attach(browser.get_screenshot_as_png(),
                  name="gstin error messages", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.check_default_tag_edit_delete_in_saved_details_shipping_details()
    allure.attach(browser.get_screenshot_as_png(),
                  name="default tag", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.Edit_button_in_after_saving_shipping_details()
    allure.attach(browser.get_screenshot_as_png(),
                  name="edit button", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.change_another_saved_value_to_default_by_clicking_mark_as_default()
    allure.attach(browser.get_screenshot_as_png(),
                  name="edit button1", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.copy_from_billing_address_check_box()
    allure.attach(browser.get_screenshot_as_png(),
                  name="copy from billing address check-box", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.capture_empty_attribute_before_copy_click()
    allure.attach(browser.get_screenshot_as_png(),
                  name="empty input feild before click", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.click_copy_button()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click copy button", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.check_clear_button()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click clear button", attachment_type=allure.attachment_type.PNG)
    Business_information_Shipping_details_address_sundry_creditors.check_after_clear_button()
    allure.attach(browser.get_screenshot_as_png(),
                  name="check input feild after clear button", attachment_type=allure.attachment_type.PNG)


def test_banking_information_address(browser):
    BusinessInformationBanking_sundry_creditors = BusinessInformationBanking(browser)
    # sample
    # business_information_billing_address = business_information(browser)
    # business_information_billing_address.click_on_business_information()
    # sample
    BusinessInformationBanking_sundry_creditors.shift_to_banking_feild()
    allure.attach(browser.get_screenshot_as_png(),
                  name="shift to banking feild", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.name_feild()
    allure.attach(browser.get_screenshot_as_png(),
                  name="name input feild", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.Account_number()
    allure.attach(browser.get_screenshot_as_png(),
                  name="account number", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.bank_name()
    allure.attach(browser.get_screenshot_as_png(),
                  name="bank time", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.IFSC_code()
    allure.attach(browser.get_screenshot_as_png(),
                  name="IFSC code", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.save_button()
    allure.attach(browser.get_screenshot_as_png(),
                  name="save button", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.edit_button_in_default_tag()
    allure.attach(browser.get_screenshot_as_png(),
                  name="edit button,default tag", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.click_on_add_another_account_button()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on another account", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.mark_as_default_button()
    allure.attach(browser.get_screenshot_as_png(),
                  name="mark as default", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.edit_in_mark_as_default()
    allure.attach(browser.get_screenshot_as_png(),
                  name="edit on mark as default", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.delete_in_mark_as_default()
    allure.attach(browser.get_screenshot_as_png(),
                  name="delete", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.click_on_upi()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on upi", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.check_upi_id_duplicate()
    allure.attach(browser.get_screenshot_as_png(),
                  name="check upi duplicate", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.delete_second_upi_id()
    allure.attach(browser.get_screenshot_as_png(),
                  name="delete second upi", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.click_on_beneficiary_code_locator()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on beneficiary code", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.bank_ledger_list()
    allure.attach(browser.get_screenshot_as_png(),
                  name="bank ledgers list", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.reclick_create_button_business_information()
    allure.attach(browser.get_screenshot_as_png(),
                  name="reclick on create button", attachment_type=allure.attachment_type.PNG)
    BusinessInformationBanking_sundry_creditors.beneficiary_code_input_locator()
    allure.attach(browser.get_screenshot_as_png(),
                  name="beneficiary code input locator", attachment_type=allure.attachment_type.PNG)


def test_contact_persons_in_business_information(browser):
    BusinessInformation_contact_persons_sundry_creditors = ContactPersons(browser)
    # sample
    # business_information_billing_address = business_information(browser)
    # business_information_billing_address.click_on_business_information()
    # sample
    BusinessInformation_contact_persons_sundry_creditors.shift_to_contact_persons()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on contact persons", attachment_type=allure.attachment_type.PNG)
    BusinessInformation_contact_persons_sundry_creditors.designation_feild_in_contact_persons()
    allure.attach(browser.get_screenshot_as_png(),
                  name="designation feild in contact persons", attachment_type=allure.attachment_type.PNG)
    BusinessInformation_contact_persons_sundry_creditors.Email_in_contact_persons()
    allure.attach(browser.get_screenshot_as_png(),
                  name="email", attachment_type=allure.attachment_type.PNG)
    BusinessInformation_contact_persons_sundry_creditors.contact_number_in_contact_persons_element()
    allure.attach(browser.get_screenshot_as_png(),
                  name="contact number", attachment_type=allure.attachment_type.PNG)
    BusinessInformation_contact_persons_sundry_creditors.work_phone_contact_number()
    allure.attach(browser.get_screenshot_as_png(),
                  name="work phone contact persons", attachment_type=allure.attachment_type.PNG)
    BusinessInformation_contact_persons_sundry_creditors.save_process_in_contact_persons()
    allure.attach(browser.get_screenshot_as_png(),
                  name="save process", attachment_type=allure.attachment_type.PNG)
    BusinessInformation_contact_persons_sundry_creditors.click_on_mark_as_default()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on mark as default", attachment_type=allure.attachment_type.PNG)
    BusinessInformation_contact_persons_sundry_creditors.social_media_All_paths()
    allure.attach(browser.get_screenshot_as_png(),
                  name="social media", attachment_type=allure.attachment_type.PNG)
    BusinessInformation_contact_persons_sundry_creditors.social_media_after_save_process()
    allure.attach(browser.get_screenshot_as_png(),
                  name="save process of social media", attachment_type=allure.attachment_type.PNG)
    BusinessInformation_contact_persons_sundry_creditors.edit_in_social_media()
    allure.attach(browser.get_screenshot_as_png(),
                  name="edit in saved social media", attachment_type=allure.attachment_type.PNG)
    BusinessInformation_contact_persons_sundry_creditors.new_social_media()
    allure.attach(browser.get_screenshot_as_png(),
                  name="new social media", attachment_type=allure.attachment_type.PNG)
    BusinessInformation_contact_persons_sundry_creditors.second_social_media_saved_data_delete()
    allure.attach(browser.get_screenshot_as_png(),
                  name="delete second saved data", attachment_type=allure.attachment_type.PNG)
    BusinessInformation_contact_persons_sundry_creditors.tenure_from_date()
    allure.attach(browser.get_screenshot_as_png(),
                  name="tenure from date", attachment_type=allure.attachment_type.PNG)
    BusinessInformation_contact_persons_sundry_creditors.tenure_end_date()
    allure.attach(browser.get_screenshot_as_png(),
                  name="tenure end date", attachment_type=allure.attachment_type.PNG)
    BusinessInformation_contact_persons_sundry_creditors.check_all_data_process_after_save()
    allure.attach(browser.get_screenshot_as_png(),
                  name="check after save", attachment_type=allure.attachment_type.PNG)
    BusinessInformation_contact_persons_sundry_creditors.edit_in_save_tenure_dates()
    allure.attach(browser.get_screenshot_as_png(),
                  name="edit in saved tenure dates", attachment_type=allure.attachment_type.PNG)


def test_opening_balance(browser):
    opening_balance_sundry_creditors = OpeningBalance(browser)
    opening_balance_sundry_creditors.click_on_opening_balance()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on opening balance", attachment_type=allure.attachment_type.PNG)
    opening_balance_sundry_creditors.opening_balance_drop_down()
    allure.attach(browser.get_screenshot_as_png(),
                  name="opening balance drop down", attachment_type=allure.attachment_type.PNG)
    opening_balance_sundry_creditors.check_maintain_bill_by_bill()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click maintain bill by bill to enable bill wise details",
                  attachment_type=allure.attachment_type.PNG)
    opening_balance_sundry_creditors.second_case_to_click_bill_wise_break_up()
    allure.attach(browser.get_screenshot_as_png(),
                  name="case-2 to check bill wise break up", attachment_type=allure.attachment_type.PNG)
    opening_balance_sundry_creditors.click_on_bill_date()
    allure.attach(browser.get_screenshot_as_png(),
                  name="click on bill date input feild", attachment_type=allure.attachment_type.PNG)
    opening_balance_sundry_creditors.reference_name()
    allure.attach(browser.get_screenshot_as_png(),
                  name="reference name", attachment_type=allure.attachment_type.PNG)
    opening_balance_sundry_creditors.due_date()
    allure.attach(browser.get_screenshot_as_png(),
                  name="due date input feild", attachment_type=allure.attachment_type.PNG)
    opening_balance_sundry_creditors.Amount_feild()
    allure.attach(browser.get_screenshot_as_png(),
                  name="amount input feild", attachment_type=allure.attachment_type.PNG)
    opening_balance_sundry_creditors.cr_dr_selection()
    allure.attach(browser.get_screenshot_as_png(),
                  name="cr/dr selection in bill wise break up", attachment_type=allure.attachment_type.PNG)
    opening_balance_sundry_creditors.single_line_checking_of_bill_wise_details()
    allure.attach(browser.get_screenshot_as_png(),
                  name="checking bill wise details", attachment_type=allure.attachment_type.PNG)
    opening_balance_sundry_creditors.double_table_in_details()
    allure.attach(browser.get_screenshot_as_png(),
                  name="double row entry in bill wise break up", attachment_type=allure.attachment_type.PNG)


def test_attachments(browser):
    Sundry_creditors_attachments = Attachments(browser)
    Sundry_creditors_attachments.add_attachments()
    allure.attach(browser.get_screenshot_as_png(),
                  name="attachments", attachment_type=allure.attachment_type.PNG)
    Sundry_creditors_attachments.save_the_ledger()
    allure.attach(browser.get_screenshot_as_png(),
                  name="save,cancel the ledger", attachment_type=allure.attachment_type.PNG)
