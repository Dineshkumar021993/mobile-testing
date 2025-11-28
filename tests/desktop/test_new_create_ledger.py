import allure

from pages.desktop.New_create_ledger import CreateLedgerMasters, LoginPage, AdditionalDetails, \
    additional_details_tax_applicability, business_information, BusinessInformationShippingDetailsAddress, \
    BusinessInformationBanking, ContactPersons, OpeningBalance, Attachments


def test_successful_login(browser):
    # Initialize LoginPage
    login_page = LoginPage(browser)
    # Navigate to the login page
    login_page.enter_username()
    login_page.click_NextButton()
    login_page.enter_password()
    login_page.click_login_button()
    # Create_ledger = CreateLedgerMasters(browser)
    # Create_ledger.click_and_select_organisation_drop_down()
    # Create_ledger.Click_CreateButton_On_MainPage()
    # Create_ledger.Click_masters_in_create_ledger()
    # Create_ledger.Click_ledgers_button()
    # Create_ledger.select_under_group()
    # Create_ledger.select_sundry_creditors_in_under_group()


def test_Masters_in_create_Ledger(browser):
    MastersCreateLedger = CreateLedgerMasters(browser)
    MastersCreateLedger.click_and_select_organisation_drop_down()
    allure.attach(browser.get_screenshot_as_png(), name="click and select organisation",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.Click_CreateButton_On_MainPage()
    allure.attach(browser.get_screenshot_as_png(), name="click create button",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.Click_masters_in_create_ledger()
    allure.attach(browser.get_screenshot_as_png(), name="click on masters",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.Click_ledgers_button()
    allure.attach(browser.get_screenshot_as_png(), name="click ledgers button",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.ledger_name_input_feild_placeholder()
    allure.attach(browser.get_screenshot_as_png(), name="ledger_name_input_feild_placeholder",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.ledger_name_input_feild_emptyfeild_error()
    allure.attach(browser.get_screenshot_as_png(), name="ledger_name_input_feild_emptyfeild_error",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.special_alphanumeric()
    allure.attach(browser.get_screenshot_as_png(), name="special_alphanumeric",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.special_characters_entry()
    allure.attach(browser.get_screenshot_as_png(), name="special_characters_entry",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.duplicate_name_checking_in_ledger_name_input()
    allure.attach(browser.get_screenshot_as_png(), name="duplicate_name_checking_in_ledger_name_input",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.enter_more_than_100_characters_in_ledger_name()
    allure.attach(browser.get_screenshot_as_png(), name="enter_more_than_100_characters_in_ledger_name",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.error_msg_checking_for_ledger_input_feild_more_than_100_characters()
    allure.attach(browser.get_screenshot_as_png(),
                  name="error_msg_checking_for_ledger_input_feild_more_than_100_characters",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.check_create_button_available_in_undergroup_drop_down()
    allure.attach(browser.get_screenshot_as_png(), name="check_create_button_available_in_undergroup_drop_down",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.click_create_button()
    allure.attach(browser.get_screenshot_as_png(), name="click_create_button",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.again_click_create_button()
    allure.attach(browser.get_screenshot_as_png(), name="again_click_create_button",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.again_click_on_ledgers()
    allure.attach(browser.get_screenshot_as_png(), name="again_click_on_ledgers",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.click_on_yes_groups_page()
    allure.attach(browser.get_screenshot_as_png(), name="click_on_yes_groups_page",
                  attachment_type=allure.attachment_type.PNG)
    # MastersCreateLedger.click_on_yes()
    # allure.attach(browser.get_screenshot_as_png(), name="click_on_yes",
    #               attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.select_under_group()
    allure.attach(browser.get_screenshot_as_png(), name="select_under_group",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.select_sundry_creditors_in_under_group()
    allure.attach(browser.get_screenshot_as_png(), name="select_sundry_creditors_in_under_group",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.click_on_view_path_with_empty_ledger_name()
    allure.attach(browser.get_screenshot_as_png(), name="click_on_view_path_with_empty_ledger_name",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.click_view_path_with_ledger_name()
    allure.attach(browser.get_screenshot_as_png(), name="click_view_path_with_ledger_name",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.click_view_path_with_ledger_name1()
    allure.attach(browser.get_screenshot_as_png(), name="click_view_path_with_ledger_name1",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.primary_group_Nature_of_group_in_view_path()
    allure.attach(browser.get_screenshot_as_png(), name="primary_group_Nature_of_group_in_view_path",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.check_default_value_in_registration_type_locator()
    allure.attach(browser.get_screenshot_as_png(), name="check_default_value_in_registration_type_locator",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.open_registration_type_dropdown_and_check_list_with_frd()
    allure.attach(browser.get_screenshot_as_png(), name="open_registration_type_dropdown_and_check_list_with_frd",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.click_on_regular_in_registration_type_dropdown()
    allure.attach(browser.get_screenshot_as_png(), name="click_on_regular_in_registration_type_dropdown",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.GST_IN_input_feild_element()
    allure.attach(browser.get_screenshot_as_png(), name="GST_IN_input_feild_element",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.send_gst_no_in_gst_feild()
    allure.attach(browser.get_screenshot_as_png(), name="send_gst_no_in_gst_feild",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.click_active_symbol_and_view_details()
    allure.attach(browser.get_screenshot_as_png(), name="click_active_symbol_and_view_details",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.check_view_details_for_correct_gst_in_input_feild()
    allure.attach(browser.get_screenshot_as_png(), name="check_view_details_for_correct_gst_in_input_feild",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.check_full_screen_and_close_in_view_details()
    allure.attach(browser.get_screenshot_as_png(), name="check_full_screen_and_close_in_view_details",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.click_on_yes_while_closing_view_details_page()
    allure.attach(browser.get_screenshot_as_png(), name="click_on_yes_while_closing_view_details_page",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.click_on_close_button_in_view_details()
    allure.attach(browser.get_screenshot_as_png(), name="click_on_close_button_in_view_details",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.check_wrong_GST_In_input_feild()
    allure.attach(browser.get_screenshot_as_png(), name="check_wrong_GST_In_input_feild",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.whether_assessee_of_other_territory_check_box()
    allure.attach(browser.get_screenshot_as_png(), name="whether_assessee_of_other_territory_check_box",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.whether_transporter_check_box_element()
    allure.attach(browser.get_screenshot_as_png(), name="whether_transporter_check_box_element",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.Pan_no_in_Tax_information()
    allure.attach(browser.get_screenshot_as_png(), name="Pan_no_in_Tax_information",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.check_tag_in_pan_feild()
    allure.attach(browser.get_screenshot_as_png(), name="check_tag_in_pan_feild",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.pan_feild_crossing_10_digits()
    allure.attach(browser.get_screenshot_as_png(), name="pan_feild_crossing_10_digits",
                  attachment_type=allure.attachment_type.PNG)
    MastersCreateLedger.TAN_feild_element()
    allure.attach(browser.get_screenshot_as_png(), name="TAN_feild_element",
                  attachment_type=allure.attachment_type.PNG)


def test_additional_details(browser):
    AdditionalDetails_sundry_creditors = AdditionalDetails(browser)
    AdditionalDetails_sundry_creditors.additional_details_side_icon_element()
    AdditionalDetails_sundry_creditors.when_icon_in_hidden_stage_check_preferences_element()
    AdditionalDetails_sundry_creditors.reclick_hidden_icon_button()
    AdditionalDetails_sundry_creditors.click_preferences_tab_with_Alt_and_preferences_button()
    AdditionalDetails_sundry_creditors.click_alias_check_box_in_feilds_tab_in_preferences()
    AdditionalDetails_sundry_creditors.description_check_box_click()
    AdditionalDetails_sundry_creditors.iec_check_box_click()
    AdditionalDetails_sundry_creditors.alias_text_in_feilds_in_preferences()
    AdditionalDetails_sundry_creditors.provide_description_text_in_feilds_preferences()
    AdditionalDetails_sundry_creditors.provide_IEC_code_text_element()
    AdditionalDetails_sundry_creditors.click_on_features()
    AdditionalDetails_sundry_creditors.default_credit_period_input_feild()
    AdditionalDetails_sundry_creditors.click_maintain_bill_bill_check_box()
    AdditionalDetails_sundry_creditors.maintain_bill_bill_text()
    AdditionalDetails_sundry_creditors.check_default_credit_period_input_feild_disable_after_selecting_maintain_bill_bill_check_box()
    AdditionalDetails_sundry_creditors.default_credit_limit_before_uncheck_maintain_bill_bill()
    AdditionalDetails_sundry_creditors.default_credit_limit_after_uncheck_maintain_bill_bill()
    AdditionalDetails_sundry_creditors.click_enable_cost_center_check_box_and_text()
    AdditionalDetails_sundry_creditors.enable_intrest_calculation_check_box_and_text()
    AdditionalDetails_sundry_creditors.price_list_default_value()
    AdditionalDetails_sundry_creditors.pricelist_dropdown_click()
    AdditionalDetails_sundry_creditors.print_list_in_price_list()
    AdditionalDetails_sundry_creditors.close_preferences_tab_element()


def test_additional_details_tax_applicability(browser):
    Additional_details_tax_applicability_sundry_creditors = additional_details_tax_applicability(browser)
    Additional_details_tax_applicability_sundry_creditors.click_on_tax_applicability()
    Additional_details_tax_applicability_sundry_creditors.click_on_space_bar_to_enable_tds()
    Additional_details_tax_applicability_sundry_creditors.pan_input_feild()
    Additional_details_tax_applicability_sundry_creditors.close_tax_applicability_feild_to_check_pan_no()
    Additional_details_tax_applicability_sundry_creditors.check_pan_feild_in_main_page_to_pan_feild_in_additional_details()
    Additional_details_tax_applicability_sundry_creditors.enter_extra_value_in_pan_to_check_error()
    Additional_details_tax_applicability_sundry_creditors.error_msg_for_more_than_10_digits()
    Additional_details_tax_applicability_sundry_creditors.residential_status_locator()
    Additional_details_tax_applicability_sundry_creditors.residential_status_default_value()
    Additional_details_tax_applicability_sundry_creditors.click_on_resedential_status_drop_down()
    Additional_details_tax_applicability_sundry_creditors.resendential_status_list_elements()
    Additional_details_tax_applicability_sundry_creditors.click_on_resident_in_resential_dropdown_element()
    Additional_details_tax_applicability_sundry_creditors.exact_click_on_resident_resendential_dropdown()
    Additional_details_tax_applicability_sundry_creditors.click_type_of_deductee_dropdown()
    Additional_details_tax_applicability_sundry_creditors.list_displays_if_resendential_dropdown_is_resident()
    Additional_details_tax_applicability_sundry_creditors.list_displays_if_resendential_dropdown_is_non_resident()
    Additional_details_tax_applicability_sundry_creditors.Tds_deduction_preference_tool_tip_with_pan()
    Additional_details_tax_applicability_sundry_creditors.Tds_deduction_preference_tool_tip_without_pan()
    Additional_details_tax_applicability_sundry_creditors.Ignore_TDS_Threshold_limit_check_box_locator()
    # Additional_details_tax_applicability_sundry_creditors.click_on_lower_deduction_details()
    # Additional_details_tax_applicability_sundry_creditors.click_on_nature_of_payment_dropdown()
    # Additional_details_tax_applicability_sundry_creditors.gather_nature_of_payment_list()
    Additional_details_tax_applicability_sundry_creditors.click_on_tcs_element()
    Additional_details_tax_applicability_sundry_creditors.click_on_tcs_toggle_element()
    Additional_details_tax_applicability_sundry_creditors.pan_feild_in_tcs_element()
    Additional_details_tax_applicability_sundry_creditors.close_tcs_feild()
    Additional_details_tax_applicability_sundry_creditors.compare_pan_with_main_page()
    Additional_details_tax_applicability_sundry_creditors.reclick_on_tax_applicability()
    Additional_details_tax_applicability_sundry_creditors.reclick_on_tcs_element()
    Additional_details_tax_applicability_sundry_creditors.reclick_on_tcs_toggle()
    Additional_details_tax_applicability_sundry_creditors.check_error_msg_after_crossing_10_characters()
    Additional_details_tax_applicability_sundry_creditors.click_on_resendential_status_drop_down()
    Additional_details_tax_applicability_sundry_creditors.check_list_in_resendential_dropdown()
    Additional_details_tax_applicability_sundry_creditors.select_resident_in_resendential_drop_down_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.collect_type_of_collectee_list_in_when_resident()
    Additional_details_tax_applicability_sundry_creditors.list_of_type_of_collectee_loop_tcs_resident()
    Additional_details_tax_applicability_sundry_creditors.click_on_non_resident_in_resendential_status_in_tcs_element()
    Additional_details_tax_applicability_sundry_creditors.TCS_collection_preference_list()
    Additional_details_tax_applicability_sundry_creditors.click_on_Ignore_threshold_limit_check_box_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.click_on_lower_deduction_details_in_tcs_element()
    Additional_details_tax_applicability_sundry_creditors.nature_of_goods_drop_down_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.list_of_nature_of_goods_in_tcs_in_create_ledger()
    Additional_details_tax_applicability_sundry_creditors.select_an_element_and_reopen_nature_of_goods_dropdown()
    Additional_details_tax_applicability_sundry_creditors.click_on_provision_drop_down()
    Additional_details_tax_applicability_sundry_creditors.gather_list_in_provision_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.click_on_element_in_provision_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.click_on_certificate_details_in_lower_deduction_details_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.check_error_msg_in_certificate_details_after_20()
    Additional_details_tax_applicability_sundry_creditors.error_msg_for_empty_input_in_applicable_from_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.applicable_from_date_in_lower_deduction_details_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.error_msg_for_improper_dae_format_in_applicable_from_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.error_msg_for_before_beggining_date_in_applicable_from_tcs()
    Additional_details_tax_applicability_sundry_creditors.applicable_to_date_empty_error_message_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.input_feild_of_applicable_to_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.error_message_for_improper_date_format_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.check_applicable_to_date_cannot_be_prior_to_applicable_from_date_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.tcs_error_message_for_100th_value_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.enter_value_in_tcs_like_100_dot_error_msg_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.error_msg_in_tcs_enter_more_than_4_decimals_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.click_on_add_record_in_lower_deduction_details_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.click_on_delete_button_in_lower_deduction_details_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.click_on_msme_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.default_value_in_registration_type_drop_down_in_msme_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.check_registration_type_list_with_frd_list_in_msme_in_tcs()
    Additional_details_tax_applicability_sundry_creditors.Date_of_registration_input_feild_in_msme()
    Additional_details_tax_applicability_sundry_creditors.udyam_registration_number_in_msme()
    Additional_details_tax_applicability_sundry_creditors.error_msg_in_udyam_registration_no_in_msme()
    Additional_details_tax_applicability_sundry_creditors.close_tax_applicability_page()


def test_business_information(browser):
    Business_information_sundry_creditors = business_information(browser)
    Business_information_sundry_creditors.click_on_business_information()
    Business_information_sundry_creditors.close_business_information_and_open_with_alt_b()
    Business_information_sundry_creditors.main_heading_list_in_business_information()
    Business_information_sundry_creditors.click_on_billing_address_in_Address()
    Business_information_sundry_creditors.name_input_feild()
    Business_information_sundry_creditors.country_feild_in_billing_details()
    Business_information_sundry_creditors.state_drop_down()
    Business_information_sundry_creditors.city_input_feild()
    Business_information_sundry_creditors.pincode_in_Address()
    Business_information_sundry_creditors.Address_line_1_in_address()
    Business_information_sundry_creditors.address_line_2()
    Business_information_sundry_creditors.contact_persons_in_Address()
    Business_information_sundry_creditors.GST_IN_display()
    Business_information_sundry_creditors.GST_IN_error_messages()
    Business_information_sundry_creditors.click_on_copy_to_shipping_address()
    Business_information_sundry_creditors.check_default_tag_edit_delete_in_saved_details()
    Business_information_sundry_creditors.Edit_button_in_after_saving()
    Business_information_sundry_creditors.change_another_saved_value_to_default_by_clicking_mark_as_default()


def test_business_information_shipping_details_Address(browser):
    Business_information_Shipping_details_address_sundry_creditors = BusinessInformationShippingDetailsAddress(browser)
    # sample
    # business_information_billing_address = business_information(browser)
    # business_information_billing_address.click_on_business_information()
    # sample
    Business_information_Shipping_details_address_sundry_creditors.click_on_Add_shipping_details()
    Business_information_Shipping_details_address_sundry_creditors.name_feild_in_shipping_details()
    Business_information_Shipping_details_address_sundry_creditors.country_feild_in_shipping_details()
    Business_information_Shipping_details_address_sundry_creditors.state_drop_down_click_shipping_details()
    Business_information_Shipping_details_address_sundry_creditors.city_input_feild_in_shipping_address()
    Business_information_Shipping_details_address_sundry_creditors.pincode_in_Address_in_shipping_address()
    Business_information_Shipping_details_address_sundry_creditors.Address_line_1_in_address_shipping_address()
    Business_information_Shipping_details_address_sundry_creditors.address_line_2_shipping_address()
    Business_information_Shipping_details_address_sundry_creditors.contact_persons_in_shipping_Address()
    Business_information_Shipping_details_address_sundry_creditors.GST_IN_display_shipping_addresss()
    Business_information_Shipping_details_address_sundry_creditors.GST_IN_error_messages_in_shipping_address()
    Business_information_Shipping_details_address_sundry_creditors.check_default_tag_edit_delete_in_saved_details_shipping_details()
    Business_information_Shipping_details_address_sundry_creditors.Edit_button_in_after_saving_shipping_details()
    Business_information_Shipping_details_address_sundry_creditors.change_another_saved_value_to_default_by_clicking_mark_as_default()
    Business_information_Shipping_details_address_sundry_creditors.copy_from_billing_address_check_box()
    Business_information_Shipping_details_address_sundry_creditors.capture_empty_attribute_before_copy_click()
    Business_information_Shipping_details_address_sundry_creditors.click_copy_button()
    Business_information_Shipping_details_address_sundry_creditors.check_clear_button()
    Business_information_Shipping_details_address_sundry_creditors.check_after_clear_button()


def test_banking_information_address(browser):
    BusinessInformationBanking_sundry_creditors = BusinessInformationBanking(browser)
    # sample
    # business_information_billing_address = business_information(browser)
    # business_information_billing_address.click_on_business_information()
    # sample
    BusinessInformationBanking_sundry_creditors.shift_to_banking_feild()
    BusinessInformationBanking_sundry_creditors.name_feild()
    BusinessInformationBanking_sundry_creditors.Account_number()
    BusinessInformationBanking_sundry_creditors.bank_name()
    BusinessInformationBanking_sundry_creditors.IFSC_code()
    BusinessInformationBanking_sundry_creditors.save_button()
    BusinessInformationBanking_sundry_creditors.edit_button_in_default_tag()
    BusinessInformationBanking_sundry_creditors.click_on_add_another_account_button()
    BusinessInformationBanking_sundry_creditors.mark_as_default_button()
    BusinessInformationBanking_sundry_creditors.edit_in_mark_as_default()
    BusinessInformationBanking_sundry_creditors.delete_in_mark_as_default()
    BusinessInformationBanking_sundry_creditors.click_on_upi()
    BusinessInformationBanking_sundry_creditors.check_upi_id_duplicate()
    BusinessInformationBanking_sundry_creditors.delete_second_upi_id()
    BusinessInformationBanking_sundry_creditors.click_on_beneficiary_code_locator()
    BusinessInformationBanking_sundry_creditors.bank_ledger_list()
    BusinessInformationBanking_sundry_creditors.reclick_create_button_business_information()
    BusinessInformationBanking_sundry_creditors.beneficiary_code_input_locator()


def test_contact_persons_in_business_information(browser):
    BusinessInformation_contact_persons_sundry_creditors = ContactPersons(browser)
    # sample
    # business_information_billing_address = business_information(browser)
    # business_information_billing_address.click_on_business_information()
    # sample
    BusinessInformation_contact_persons_sundry_creditors.shift_to_contact_persons()
    BusinessInformation_contact_persons_sundry_creditors.designation_feild_in_contact_persons()
    BusinessInformation_contact_persons_sundry_creditors.Email_in_contact_persons()
    BusinessInformation_contact_persons_sundry_creditors.contact_number_in_contact_persons_element()
    BusinessInformation_contact_persons_sundry_creditors.work_phone_contact_number()
    BusinessInformation_contact_persons_sundry_creditors.save_process_in_contact_persons()
    BusinessInformation_contact_persons_sundry_creditors.click_on_mark_as_default()
    BusinessInformation_contact_persons_sundry_creditors.social_media_All_paths()
    BusinessInformation_contact_persons_sundry_creditors.social_media_after_save_process()
    BusinessInformation_contact_persons_sundry_creditors.edit_in_social_media()
    BusinessInformation_contact_persons_sundry_creditors.new_social_media()
    BusinessInformation_contact_persons_sundry_creditors.second_social_media_saved_data_delete()
    BusinessInformation_contact_persons_sundry_creditors.tenure_from_date()
    BusinessInformation_contact_persons_sundry_creditors.tenure_end_date()
    BusinessInformation_contact_persons_sundry_creditors.check_all_data_process_after_save()
    BusinessInformation_contact_persons_sundry_creditors.edit_in_save_tenure_dates()
    BusinessInformation_contact_persons_sundry_creditors.NOtes_text_area_check()


def test_opening_balance(browser):
    opening_balance_sundry_creditors = OpeningBalance(browser)
    opening_balance_sundry_creditors.click_on_opening_balance()
    opening_balance_sundry_creditors.opening_balance_drop_down()
    opening_balance_sundry_creditors.check_maintain_bill_by_bill()
    opening_balance_sundry_creditors.second_case_to_click_bill_wise_break_up()
    opening_balance_sundry_creditors.click_on_bill_date()
    opening_balance_sundry_creditors.reference_name()
    opening_balance_sundry_creditors.due_date()
    opening_balance_sundry_creditors.Amount_feild()
    opening_balance_sundry_creditors.cr_dr_selection()
    opening_balance_sundry_creditors.single_line_checking_of_bill_wise_details()
    opening_balance_sundry_creditors.double_table_in_details()


def test_attachments(browser):
    Sundry_creditors_attachments = Attachments(browser)
    Sundry_creditors_attachments.add_attachments()
