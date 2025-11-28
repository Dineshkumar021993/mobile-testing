import allure
from selenium.common.exceptions import NoSuchElementException, TimeoutException, StaleElementReferenceException, \
    ElementNotInteractableException, ElementClickInterceptedException, WebDriverException
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_locator = (By.ID, "emailOrPhoneNum")
        self.nextbutton_locator = (By.XPATH, '//button[@data-testid="sign-in-verify"]')
        self.password_locator = (By.XPATH, '//input[@id="password"]')
        self.login_button_locator = (By.XPATH, '//button[normalize-space(text())="Sign in"]')

    def enter_username(self):
        try:
            wait = WebDriverWait(self.driver, 50, poll_frequency=3,
                                 ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
            enter_username = wait.until(
                EC.presence_of_element_located(self.username_locator))
            enter_username.send_keys("devuser@lotusinsights.in")
        except (StaleElementReferenceException, TimeoutException, StaleElementReferenceException):
            pass

    def click_NextButton(self):
        try:
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            Click_next_button = wait.until(
                EC.element_to_be_clickable(self.nextbutton_locator))
            # Click_CreateButton_On_MainPage.click()
            self.driver.execute_script("arguments[0].click();", Click_next_button)
        except (ElementClickInterceptedException, TimeoutException, StaleElementReferenceException):
            pass

    def enter_password(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException,
                                                 TimeoutException])
        enter_password = wait.until(
            EC.presence_of_element_located(self.password_locator))
        enter_password.send_keys("Dev@123")

    def click_login_button(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_login_button = wait.until(
            EC.element_to_be_clickable(self.login_button_locator))
        # Click_CreateButton_On_MainPage.click()
        self.driver.execute_script("arguments[0].click();", Click_login_button)


@allure.severity(allure.severity_level.CRITICAL)
class CreateLedgerMasters:
    def __init__(self, driver):
        self.driver = driver
        self.click_organisation_button_drop_down = (
            By.XPATH, '//span[@class="p-dropdown-trigger-icon p-clickable pi pi-chevron-down"]')
        self.select_organisation = (By.XPATH, '//div[normalize-space(text())="Celestial Ventures"]')
        self.click_CreateButton_On_MainPage = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_on_new_button = (By.XPATH, '//button[@class="btn btn-warning btn-sm"]')
        self.click_masters_in_create_ledger = (By.XPATH,
                                               '//button[@class="btn btn-light btn-lg font-size-14 text-dark text-start border-radius-5px b-l-highlight"]')
        self.click_on_ledgers_in_masters_in_create_ledger = (By.XPATH, '//button[text()="Ledgers"]')
        self.click_ledgers_input_feild = (
            By.XPATH,
            '//input[@id="i1" and @placeholder="Ledger Name" and @class="form-control h-40px  f-c-b has-error"]')
        self.error_message_of_crossing_50_characters_in_ledger_name = (
            By.XPATH, '//i[@aria-label="The maximum characters allowed is 50 characters."]')
        self.click_on_view_path = (By.XPATH, '//button[normalize-space(text())="View Path"]')
        self.error_message_of_empty_value_of_ledger_name = (By.XPATH, '//i[@aria-label="Ledger name is required"]')
        self.click_on_under_group_drop_down = (By.XPATH, '//i[@class="fi fi-ss-angle-small-down font-size-18"]')
        self.click_on_direct_income_group_in_drop_down = (By.XPATH, '//li[normalize-space(text())="Direct Incomes"]')
        self.additional_feild_hidden_button = (By.XPATH,
                                               '//span[normalize-space(text())="Additional Details"]//ancestor::p/parent::div//'
                                               'following-sibling::div[2]//child::button[@class="btn btn-light btn-sm collapse-expand-btn"]')
        self.capture_toast_message_for_empty_ledger_name_click_view_path = (
            By.XPATH, '//div[normalize-space(text())="Ledger name is required."]')
        self.click_on_alias = (By.XPATH, '//input[@class="form-control  h-40px  f-c-b bg-white" and @name="alias"]')
        self.click_on_description = (By.XPATH, '//textarea[@name="description" and @placeholder="Description"]')
        self.click_on_preferences = (By.XPATH, '(//span[@class="add-long-text"])[1]')
        self.alias_check_box_in_prefrences = (By.XPATH,
                                              '//div[@class="p-checkbox-box"]')
        self.description_check_box_in_preferences = (By.XPATH,
                                                     '//label[normalize-space(text())="Provide Description"]//parent::div//child::div[@class="p-checkbox p-component"]')
        self.alias_text = (By.XPATH, '(//p[@class="font-size-14 mb-0 text-color-2"])[1]')
        self.description_text = (By.XPATH, '(//p[@class="font-size-14 mb-0 text-color-2"])[2]')
        self.alias_text = (By.XPATH,
                           '//p[normalize-space(text())="It is a short name for the ledger. This determines whether to ask the user for “Alias” or not."]')
        self.description_text = (By.XPATH,
                                 '//p[normalize-space(text())="Ledger description is the additional comments that a user wants to provide for “Ledger”. Upto 140 character may required."]')
        self.IEC_text_locator = (By.XPATH,
                                 '//p[normalize-space(text())="Enable this option to provide import Export Code of the Customer/Supplier"]')
        self.click_on_features = (By.XPATH, '//button[normalize-space(text())="Features"]')
        self.click_on_close_button = (By.XPATH, '//span[@class ="p-dialog-header-close-icon pi pi-times"]')
        self.ledger_currency_drop_down = (By.XPATH, '//input[@name="orgCurrencyId"]')
        self.Australian_dollar_button_ledger_currency_dropdown = (
            By.XPATH, '//li[normalize-space(text())="Australian Dollar"]//parent::ul[@aria-labelledby="pf1-label"]//li')
        self.click_on_maintain_bill_by_bill_check_box = (By.XPATH,
                                                         '//label[normalize-space(text())="Maintain Bill by Bill"]//parent::div//child::div[@class="p-checkbox p-component"]')
        self.maintain_bill_by_bill_text = (By.XPATH, '(//p[@class="font-size-14 mb-0 text-color-2"])[1]')
        self.enable_cost_center = (By.XPATH,
                                   '//label[normalize-space(text())="Enable Cost Center"]//parent::div//child::div[@class="p-checkbox p-component"]')
        self.enable_cost_center_text = (By.XPATH,
                                        '//p[normalize-space(text())="If “Cost Center” is enabled, they will be activated in “Vouchers” whenever this ledger is used."]')
        self.Enable_intrest_calculation_check_box = (By.XPATH,
                                                     '//label[normalize-space(text())="Enable Interest Calculation"]//parent::div//child::div[@class="p-checkbox p-component"]')
        self.Enable_intrest_calculation_check_box_text = (By.XPATH, '(//p[@class="font-size-14 mb-0 text-color-2"])[3]')
        self.Type_of_ledger_drop_down = (By.XPATH, ' //input[@name="typeOfLedger" and @id="pty"]')

        self.type_of_ledger_drop_down_list = (By.XPATH,
                                              '//ul[@class="MuiAutocomplete-listbox autocomplete-listbox css-ue1yok" and @aria-labelledby="pty-label"]//li')
        self.not_applicable_in_type_of_ledger = (By.XPATH, '(//li[normalize-space(text())="Not Applicable"])[1]')
        self.method_of_rounding_drop_down = (By.XPATH,
                                             '//input[@class="MuiInputBase-input MuiOutlinedInput-input MuiInputBase-inputSizeSmall MuiInputBase-inputAdornedEnd MuiAutocomplete-input MuiAutocomplete-inputFocused css-b52kj1" and @name="roundingMethod"]')
        self.method_of_rounding_drop_down_list = (By.XPATH,
                                                  '//ul[@class="MuiAutocomplete-listbox autocomplete-listbox css-ue1yok" and @aria-labelledby="pf9-label"]//li')
        self.click_on_invoice_rounding = (By.XPATH, '//li[normalize-space(text())="Invoice Rounding"]')
        self.not_applicable_method_in_method_of_rounding = (
            By.XPATH, '(//li[normalize-space(text())="Not Applicable"])[2]')
        self.close_button_in_preferences = (
            By.XPATH,
            '//div[normalize-space(text())="Preferences"]//following-sibling::div//button[@aria-label="Close" and @class="p-dialog-header-icon p-dialog-header-close p-link"]')
        self.alias_feild_in_main_page = (By.XPATH, '//input[@name="alias" and @id="al"]')
        self.description_feild_in_main_page = (By.XPATH, '//textarea[@name="description" and @id="de"]')
        self.Tax_applicability_button = (By.XPATH, '//span[normalize-space(text())="Tax Applicability"]')
        self.Tax_applicability_close_button = (By.XPATH, '//span[@class="p-dialog-header-close-icon pi pi-times"]')
        self.Tax_applicability_button_ALT_2 = (By.XPATH, '(//span[@class="key-btn"])[2]')
        self.list_in_tax_applicability = (By.XPATH, '//div[@class="btn-group btn-tabs-list"]//button')
        self.gst_toggle_button = (By.XPATH, '//span[@class="p-inputswitch-slider"]')
        self.name_feild_in_gst_in_tax_applicability = (By.XPATH, '//input[@name="gstName" and @id="gn"]')
        self.applicable_from_in_gst_in_tax_applicability = (By.XPATH, '//input[@name="applicableFrom" and @id="g5"]')
        self.hsn_code_in_gst_in_tax_applicability = (By.XPATH, '//input[@name="hsnSac" and @id="g6"]')
        self.taxability_drop_down_in_gst_tax_applicability = (By.XPATH, '//input[@id="g8" and @name="taxability"]')
        self.taxability_list_taxability_drop_down = (
            By.XPATH, '//li[normalize-space(text())="Exempt"]//parent::ul[@aria-labelledby="g8-label"]/li')
        # '//p[normalize-space(text())="Is GST Applicable"]//parent::div//following-sibling::div//div/div/div//following-sibling::span[@class="p-inputswitch-slider"]')
        self.tds_toggle_button = (By.XPATH,
                                  '//p[normalize-space(text())="Is TDS Applicable"]//parent::div//following-sibling::div//div/div/div//following-sibling::span[@class="p-inputswitch-slider"]')
        self.tds_clicking = (By.XPATH, '//button[text()="TDS"]')
        self.nature_of_payment_drop_down_in_tds = (By.XPATH, '//input[@id="td6" and @name="natOfPayment"]')
        self.nature_of_payment_drop_down_in_tds_create_button = (
            By.XPATH, '//button[@class="btn btn-secondary btn-sm btn-block overflow-elipsis b-r-3"]')
        self.tcs_button_click = (By.XPATH, '//button[normalize-space(text())="TCS"]')
        self.tcs_toggle_button = (By.XPATH,
                                  '//p[normalize-space(text())="Is TCS Applicable"]//parent::div//following-sibling::div/div/div/div/following-sibling::span[@class="p-inputswitch-slider"]')
        self.tcs_nature_of_goods_text = (By.XPATH, '//label[normalize-space(text())="Nature of Goods"]')
        self.tcs_nature_of_goods_drop_down_click = (
            By.XPATH, '//input[@name="organizationTcsNatureOfGoodId" and @id="tc6"]')
        self.tcs_nature_of_goods_create_new_button = (By.XPATH, '//li[@class="d-grid ps-2 pe-2 Mui-focused"]')
        self.list_in_banking_in_business_applicability = (By.XPATH, '//div[@class="row mt-3"]/div/div/button/div/div/p')
        self.click_on_business_information = (By.XPATH, '//span[normalize-space(text())="Business Information"]')
        self.close_business_information_tab = (
            By.XPATH, '//button[@class="p-dialog-header-icon p-dialog-header-close p-link" and @aria-label="Close"]')
        self.business_information_elements_list = (By.XPATH, '//div[@class="btn-group btn-tabs-list"]//button')
        self.click_on_banking_button = (By.XPATH, '//button[normalize-space(text())="Banking"]')
        self.click_on_name_feild_in_banking_in_business_information = (By.XPATH, '//input[@id="ba1"]')
        self.list_of_elements_in_banking_for_keyboard_navigation = (
            By.XPATH, '(//div[@class="row"])[5]/div/div/label/following-sibling::span/div/input')
        self.error_message_of_name_more_than_50_in_banking_in_business_information = (
            By.XPATH, '//i[@aria-label="Maximum characters"]')
        self.Account_number_in_banking_in_business_information = (
            By.XPATH, '//input[@name="accountNumber" and @id="ba2"]')
        self.error_message_of_invalid_account_account_no = (By.XPATH, '//i[@aria-label="Invalid Account number"]')
        self.error_message_of_name_empty_feild = (By.XPATH, '//i[@aria-label="Account holder\'s is required"]')
        self.bank_name_feild_in_business_information = (By.XPATH, '//input[@name="bankName" and @id = "ba3"]')
        self.ifsc_in_banking_in_business_information = (By.XPATH, '//input[@name="ifsCode" and @id="ba4"]')
        self.error_message_of_wrong_IFSC_code = (By.XPATH,
                                                 '//i[@aria-label=" Invalid IFSC code Must start with  4 alphabets, followed by 0 and 6 numbers/alphabets."]')
        self.click_yes_in_alert_message = (By.XPATH, '//button[@id="ACCEPCONFIRM"]')
        self.click_on_no_in_alert_message_in_ifsc_code = (By.XPATH, '//button[@id="REJECCONFIRM"]')
        self.click_on_swift_code = (By.XPATH, '//input[@name="swiftCode" and @id="ba5"]')
        self.error_message_in_swift_code = (
            By.XPATH, '//i[@aria-label="SWIFT codes can contain either 8 or 11 alphanumeric characters"]')
        self.error_message_for_special_characters_in_swift_code = (By.XPATH, '//i[@aria-label="Invalid SWIFT Code"]')
        self.click_on_upi_id_list = (By.XPATH, '(//i[@class="fi fi-bs-angle-right font-size-12"])[1]')
        self.list_of_saved_details_of_banking = (
            By.XPATH, '//div[@class="col-12 mb-2"]/span | //div[@class="row mb-1"] /div/p')
        self.default_button_in_saved_details_in_banking = (By.XPATH, '//span[normalize-space(text())="Default"]')
        self.click_on_elipses_in_saved_banking_details = (
            By.XPATH, '//i[@class="fi fi-br-menu-dots-vertical"]')
        self.click_on_edit_in_banking_details = (By.XPATH, '//button[@id="c10"]')
        self.click_on_delete_in_saved_banking_details_in_business_information = (
            By.XPATH, '//button[@id="c20"]')
        self.click_back_after_edit_option = (
            By.XPATH, '//p[text()="Add Bank Account" ]/button[@class="btn btn-link text-color-1 btn-sm p-0"]')
        self.Add_another_account_in_banking = (By.XPATH, '//button[@id="ADDBANK"]')
        self.click_on_upi_id_hidden_icon = (By.XPATH, '//p[normalize-space(text())="UPI ID"]')
        self.upi_id_input_box_in_banking = (
            By.XPATH, '//input[@name="uPIDetails[0].uPIID"  and @id="u0" and @placeholder="UPI ID"]')
        self.add_another_upi_id_button = (By.XPATH, '//button[text()="Add another UPI ID" and @id="ADDUPI"]')
        self.click_on_beneficiary_code = (By.XPATH, '//p[normalize-space(text())="Beneficiary Code"]')
        self.ledger_dropdown_in_beneficiary_in_banking_in_business_information = (
            By.XPATH, '//input[@id ="bc10" and @name="beneficiaryDetails[0].refID"]')
        self.ledger_list_in_beneficiary_dropdown = (By.XPATH,
                                                    '//ul[@class ="MuiAutocomplete-listbox autocomplete-listbox css-ue1yok" and @ aria-labelledby="bc10-label"]')
        self.click_on_kitaab_image = (By.XPATH, '(//li[@class="nav-item"])[1]')
        self.click_on_ledgers_for_ledgers_list = (By.XPATH, '//div[normalize-space(text())="Ledgers"]')
        self.click_on_first_50_ledgers_list = (By.XPATH, '//tbody[@class="p-datatable-tbody"]/tr/td[1]')
        self.five_pages_no_s_list_in_ledgers_list = (By.XPATH, '//span[@class="p-paginator-pages"]//button')
        self.beneficiary_code_in_beneficiary_code_in_banking_in_business_information = (
            By.XPATH, '//input[@id ="bc20" and @name="beneficiaryDetails[0].beneficiaryCode"]')
        self.ledger_name_button_in_primary_group = (By.XPATH, '//button[@class="btn btn-primary btn-sm"]')
        self.under_group_feild_in_primary_group = (
            By.XPATH, '//p[normalize-space(text())="Direct Incomes" and @class="font-size-16 text-color-1 mb-0"]')
        self.parent_group_of_under_group_in_primary_group_pop_up = (
            By.XPATH, '//p[@class="font-size-16 text-color-1 mb-0 text-center"]')
        self.additional_details_list = (By.XPATH,
                                        '//span[@aria-label="Preferences (Alt+1)"]//ancestor::div[2]//ancestor::ul[@class="list-group sidemenu-voucher-list mt-2 add-icons-size"]')
        self.error_message_for_description_feild_more_than_100_characters = (By.XPATH,
                                                                             '[@aria-label="The maximum characters allowed is 100 characters." and @class="fi fi-br-info font-size-14"]')
        self.add_add_new_ledger_in_beneficiary_code_in_banking_in_business_information = (
            By.XPATH, '//button[@id="ADDBEN"]')
        self.delete_button_in_beneficiary_code = (By.XPATH, '(//td[@class="p-1"])[1]')
        self.click_on_contact_persons_in_banking_in_business_information = (
            By.XPATH, '//button[normalize-space(text())="Contact Persons"]')
        self.click_on_salutation_dropdown_in_contact_persons_in_business_information = (
            By.XPATH, '//input[@id="c1" and @name="salutation"]')
        self.list_on_salutation_items_in_banking_in_business_information = (
            By.XPATH, '//li[text()="Mr."]//parent::ul//li')
        self.full_name_in_contact_persons_in_business_information = (By.XPATH, '//input[@name="fullName" and @id="c2"]')
        self.designation_feild_in_contact_persons_in_business_information = (
            By.XPATH, '//input[@name="designation" and @id="c3"]')
        self.email_in_contact_persons_in_business_information = (By.XPATH, '//input[@name="email" and @id="c4"]')
        self.error_message_of_wrong_email = (By.XPATH, '//i[@aria-label="Enter a valid email"]')
        self.mobile_no_contact_persons_in_business_information = (By.XPATH, '//input[@name="phoneNo" and @id="c5"]')
        self.error_message_for_wrong_mobile_number = (By.XPATH, '//i[@aria-label="Invalid phone number"]')
        self.work_phone_feild_in_banking_in_business_information = (By.XPATH, '//input[@name="workPhone" and @id="c6"]')
        self.Linked_in_input_feild_in_business_information = (By.XPATH, '//input[@name="linkedIn" and @id="c7"]')
        self.facebook_input_feild_in_banking_in_business_information = (
            By.XPATH, '//input[@name="facebook" and @id="c8"]')
        self.twitter_input_feild_in_banking_in_business_information = (
            By.XPATH, '//input[@name="twitter" and @id="c9"]')
        self.Instagram_input_feild_in_banking_in_business_information = (
            By.XPATH, '// input[ @ name = "instagram" and@id="c10"]')
        self.click_on_opening_balance = (By.XPATH, '//span[normalize-space(text())="Opening Balance"]')
        self.close_button_in_opening_balance = (By.XPATH,
                                                '//div[normalize-space(text())="Opening Balance"]//following-sibling::div//button[@class="p-dialog-header-icon p-dialog-header-close p-link" and @aria-label="Close"]')
        self.open_balance_value_input_feild = (By.XPATH, '//input[@name="unitPrice" and @id="ob2"]')
        self.unit_value_selection_for_opening_balance_input_feild = (By.XPATH,
                                                                     '(//button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[2]')
        self.error_message_of_duplicate_alias_text_in_ledger_name = (By.XPATH,
                                                                     '//i[@class="fi fi-br-info font-size-14" and @aria-label="Ledger Name and Alias cannot be the same."]')
        self.list_of_unit_values_in_opening_balance = (By.XPATH, '//li[normalize-space(text())="Dr"]//parent::ul/li')
        self.bill_wise_break_up_text = (By.XPATH, '//p[normalize-space(text())="Bill wise Break - Up"]')
        self.below_text_of_bill_wise_break_up_text = (
            By.XPATH, '//p[normalize-space(text())="For above entered amount provide bill wise break-up"]')
        self.date_feild_in_bill_wise_break_up_table_locator = (
            By.XPATH, '//input[@name="ledgerOpeningBalBreakUpInfo[0].date" and @id="obp10"]')
        self.name_feild_in_bill_wise_break_up_table = (
            By.XPATH, '//input[@name="ledgerOpeningBalBreakUpInfo[0].name" and @id="obp20"]')
        self.error_message_for_name_feild_more_than_50_characters = (
            By.XPATH, '//i[@aria-label="Maximum characters" and @class="fi fi-br-info font-size-14"]')
        self.due_date_input_feild_in_bill_wise_break_up = (
            By.XPATH, '//input[@id="obp30" and @name="ledgerOpeningBalBreakUpInfo[0].dueDate"]')
        self.amount_in_input_feild_in_bill_wise_break_up = (
            By.XPATH, '//input[@name="ledgerOpeningBalBreakUpInfo[0].amount" and @id="obp40"]')
        self.error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up = (
            By.XPATH, '//i[@class="fi fi-br-info font-size-14" and @aria-label="invalid Amount"]')
        self.cr_dr_selection_slab_wise_details = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.list_of_cr_dr_values_in_bill_wise_break_up = (
            By.XPATH, '//li[normalize-space(text())="Dr"]//parent::ul/li')
        self.Add_button_in_bill_wise_for_new_feild = (
            By.XPATH, '//button[normalize-space(text())="Add Record" and @id="obpAdd" ]')
        self.delete_button_in_slab_wise_rates = (
            By.XPATH, '//button[@class="btn btn-link text-danger btn-sm"  and @id="Del0"]')
        self.table_row_element_for_delete_button = (
            By.XPATH, '(//tr[@class="hover-btns-td-focus" and @tabindex="1"])[1]')
        self.cr_dr_text_for_vertical_scrolling = (By.XPATH, '//th[normalize-space(text())="Dr/Cr"]')

    # def parameters(self):
    #     try:
    #         time.sleep(20)
    #         actions = ActionChains(self.driver)
    #         # Move to the desired element and click at a specific location (e.g., x=100, y=200)
    #         actions.move_by_offset(100, 200).click().perform()
    #         print("hai dinesh")
    #         time.sleep(5)
    #         actions.send_keys(Keys.ESCAPE).perform()
    #         time.sleep(3)
    #     except WebDriverException:
    #         pass

    # alert = self.driver.switch_to.alert
    #
    # # Get the text of the alert
    # alert_text = alert.text
    # print("Alert text:", alert_text)
    #
    # # Perform the desired action (e.g., clicking "Cancel")
    # alert.dismiss()

    def click_and_select_organisation_drop_down(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        dropdown_click = wait.until(
            EC.element_to_be_clickable(self.click_organisation_button_drop_down))
        self.driver.execute_script("arguments[0].click();", dropdown_click)
        time.sleep(3)

        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        select_organisation_locator = wait.until(
            EC.element_to_be_clickable(self.select_organisation))
        self.driver.execute_script("arguments[0].click();", select_organisation_locator)

    def Click_CreateButton_On_MainPage(self):
        try:
            wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3,
                                 ignored_exceptions=[Exception, TimeoutException])
            Click_CreateButton_On_MainPage_locator = wait.until(
                EC.element_to_be_clickable(self.click_CreateButton_On_MainPage))
            self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage_locator)
            return Click_CreateButton_On_MainPage_locator
        except (ElementNotInteractableException, StaleElementReferenceException, TimeoutException) as e:
            print(f"exception as :{e}")
            pass

    def click_on_new_button_element(self):
        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        click_on_new_button_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_new_button))
        self.driver.execute_script("arguments[0].click();", click_on_new_button_locator)
        return click_on_new_button_locator

    def Click_masters_in_create_ledger(self):
        try:
            wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3,
                                 ignored_exceptions=[Exception, TimeoutException])
            Click_masters_in_create_ledger_locator = wait.until(
                EC.presence_of_element_located(self.click_masters_in_create_ledger))
            Click_masters_in_create_ledger_locator.click()
            # self.driver.execute_script("arguments[0].click();", Click_masters_in_create_ledger_locator)
            return Click_masters_in_create_ledger_locator
        except (TimeoutException, ElementNotInteractableException, StaleElementReferenceException):
            pass
        time.sleep(5)

    def Click_on_ledgers_in_masters_in_create_ledger(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=1, ignored_exceptions=[TimeoutException])
            Click_on_ledgers_in_masters_in_create_ledger_locator = wait.until(
                EC.presence_of_element_located(self.click_on_ledgers_in_masters_in_create_ledger))
            Click_on_ledgers_in_masters_in_create_ledger_locator.click()
            return Click_on_ledgers_in_masters_in_create_ledger_locator
        except (StaleElementReferenceException, ElementNotInteractableException, TimeoutException):
            pass
        time.sleep(7)

    def enter_text_in_input_feild(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        ledger_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.click_ledgers_input_feild))
        text = "Dineshkumar123451@###"
        ledger_input_feild_locator.send_keys(text * 5)

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        error_message_of_crossing_50_characters_in_ledger_name_locator = wait.until(
            EC.presence_of_element_located(self.error_message_of_crossing_50_characters_in_ledger_name))

        if error_message_of_crossing_50_characters_in_ledger_name_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_of_crossing_50_characters_in_ledger_name_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_of_crossing_50_characters_in_ledger_name_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "The maximum characters allowed is 50 characters."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Transaction Type is not displayed")

        text_enter = ledger_input_feild_locator.get_attribute("value")

        for _ in text_enter:
            ledger_input_feild_locator.send_keys(Keys.BACKSPACE)
            time.sleep(0.1)
        return ledger_input_feild_locator

    def empty_value_in_ledger_feild(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
            ledger_input_feild_locator = wait.until(
                EC.element_to_be_clickable(self.click_ledgers_input_feild))

            ledger_input_feild_locator.click()

            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
            error_message_of_empty_value_ledger_name_locator = wait.until(
                EC.presence_of_element_located(self.error_message_of_empty_value_of_ledger_name))

            if error_message_of_empty_value_ledger_name_locator.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(error_message_of_empty_value_ledger_name_locator).perform()
                # Capture the text of the error message
                error_message_text = error_message_of_empty_value_ledger_name_locator.get_attribute("aria-label")
                # Expected error message
                expected_error_message = "This feild is required"  # Replace with your expected error message
                if error_message_text == expected_error_message:
                    print("Validation error message matches the expected error message:", error_message_text)
                else:
                    print("Validation error message does not match the expected error message. Actual:",
                          error_message_text)
            else:
                print("validation message in Transcation Type is not displayed")
            return ledger_input_feild_locator

        except (StaleElementReferenceException, TimeoutException, AttributeError, ElementClickInterceptedException):
            pass

    def select_undergroup(self):
        try:
            wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_on_undergroup_drop_down = wait.until(
                EC.element_to_be_clickable(self.click_on_under_group_drop_down))
            self.driver.execute_script("arguments[0].click();", click_on_undergroup_drop_down)
            return click_on_undergroup_drop_down

        except ElementClickInterceptedException:
            pass

    def click_direct_income_group_in_dropdown(self):
        try:
            wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_on_under_group_direct_incomes = wait.until(
                EC.element_to_be_clickable(self.click_on_direct_income_group_in_drop_down))
            self.driver.execute_script("arguments[0].click();", click_on_under_group_direct_incomes)
            time.sleep(5)
            return click_on_under_group_direct_incomes
        except ElementClickInterceptedException:
            pass

    def additional_feilds_hidden_button_element(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        additional_feild_hidden_button_locator = wait.until(
            EC.element_to_be_clickable(self.additional_feild_hidden_button))
        self.driver.execute_script("arguments[0].click();", additional_feild_hidden_button_locator)
        time.sleep(3)
        self.driver.execute_script("arguments[0].click();", additional_feild_hidden_button_locator)

    def additional_feilds_list_items(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        additional_feild_hidden_button_locator = wait.until(
            EC.presence_of_all_elements_located(self.additional_details_list))
        print(len(additional_feild_hidden_button_locator))
        frd_list = ["Preferences", "Tax Applicability", "Opening Balance", "Attachments"]
        for element in additional_feild_hidden_button_locator:
            element_text = element.text
            if any(item in element_text for item in frd_list):
                print(f"elements in:,'additional_feild_hidden_button_locator' and frd_list are equal")
            else:
                print(f"elements in:,'additional_feild_hidden_button_locator' and frd_list are not equal")

    def click_view_path_locator(self):
        try:
            wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_on_view_path_element = wait.until(
                EC.element_to_be_clickable(self.click_on_view_path))
            self.driver.execute_script("arguments[0].click();", click_on_view_path_element)
            return click_on_view_path_element
        except (StaleElementReferenceException, ElementClickInterceptedException):
            pass

    def toast_message_for_view_path_without_entering_ledger_name(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        capture_toast_message_for_empty_ledger_name_click_view_path_element = wait.until(
            EC.presence_of_element_located(self.capture_toast_message_for_empty_ledger_name_click_view_path))
        text = capture_toast_message_for_empty_ledger_name_click_view_path_element.text
        Expected_value = "Ledger name is required"
        if capture_toast_message_for_empty_ledger_name_click_view_path_element.is_displayed():
            print("toast message is displayed")
            if text == Expected_value:
                print("both expected text and text of toast message of empty ledger name are equal")
            else:
                print("both expected text and text of toast message of empty ledger name are not equal")
        else:
            print("toast message is not displayed")

    # def enter_ledger_name_and_check_view_path(self):
    #     try:
    #         enter_text_in_input_feild1 = self.enter_text_in_input_feild()
    #         enter_text_in_input_feild1.send_keys("car")
    #         text_in_ledger_name_in_main_page = enter_text_in_input_feild1.text
    #         time.sleep(3)
    #         click_view_path_locator1 = self.click_view_path_locator()
    #         click_view_path_locator1.click()
    #         time.sleep(5)
    #         wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #         ledger_name_button_in_primary_group = wait.until(
    #             EC.visibility_of_element_located(self.ledger_name_button_in_primary_group))
    #         text_in_ledger_in_primary_group = ledger_name_button_in_primary_group.text
    #         time.sleep(7)
    #         actions = ActionChains(self.driver)
    #         actions.send_keys(Keys.ESCAPE).perform()
    #         if text_in_ledger_name_in_main_page == text_in_ledger_in_primary_group:
    #             print("Both the texts text_in_ledger_name_in_main_page and text_in_ledger_in_primary_group are equal")
    #         else:
    #             print(
    #                 "Both the texts text_in_ledger_name_in_main_page and text_in_ledger_in_primary_group are not equal")
    #     except (ElementClickInterceptedException, TimeoutException):
    #         pass

    def check_alias_is_displaying_before_clicking_in_preferences_in_main_page(self):
        try:
            wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
            alias_feild_in_main_page_locator = wait.until(
                EC.presence_of_element_located(self.alias_feild_in_main_page))
            if alias_feild_in_main_page_locator.is_displayed():
                print("alias page is displayed before check box is clicking")
            else:
                print("alias page not displayed")
            return alias_feild_in_main_page_locator
        except (AttributeError, TimeoutException, ElementNotInteractableException):
            pass

    def check_description_feild_is_displaying_before_clicking_in_preferences_in_main_page(self):
        try:
            wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
            description_feild_in_main_page_locator = wait.until(
                EC.presence_of_element_located(self.description_feild_in_main_page))
            if description_feild_in_main_page_locator.is_displayed():
                print("description feild enable before clicking check box in preferences")
            else:
                print("description feild not displayed")
            return description_feild_in_main_page_locator
        except (AttributeError, TimeoutException, ElementNotInteractableException):
            pass
        time.sleep(7)

    def click_prefrences_tab(self):
        try:
            wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_on_preferences_locator = wait.until(
                EC.element_to_be_clickable(self.click_on_preferences))
            self.driver.execute_script("arguments[0].click();", click_on_preferences_locator)
            # click_on_preferences_locator.click()
            return click_on_preferences_locator
        except TimeoutException:
            pass
        time.sleep(5)

    def alias_check_box_element_and_description_IEC_code(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
            alias_check_box_locator = wait.until(
                EC.presence_of_all_elements_located(self.alias_check_box_in_prefrences))
            for elements in alias_check_box_locator:
                if elements.is_selected():
                    print("it is in selected state")
                else:
                    elements.click()
                    time.sleep(3)
                    print("it is clicked after selection")
            time.sleep(3)
        except (ElementClickInterceptedException, TimeoutException):
            pass

    def alias_text_element(self):
        try:
            wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
            alias_text_locator = wait.until(
                EC.presence_of_element_located(self.alias_text))
            Expected_text = "It is a short name for the ledger.This determines whether to ask the user for 'Alias' or not."
            if alias_text_locator.text == Expected_text:
                print("alias text and Excepted text are equal")
            else:
                print("alias text and Excepted text are not equal")
        except TimeoutException:
            pass

    def description_text_element(self):
        try:
            wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[TimeoutException])
            description_text_locator = wait.until(
                EC.presence_of_element_located(self.description_text))
            Expected_text = "Ledger description is the additional comments that a user wants to provide for 'Ledger'.Upto 140 character may required"
            if description_text_locator.text == Expected_text:
                print("description text and Excepted text are equal")
            else:
                print("description text and Excepted text are  not equal")
        except TimeoutException:
            pass

    def IEC_text(self):
        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[TimeoutException])
        IEC_text_locator_element = wait.until(
            EC.presence_of_element_located(self.IEC_text_locator))
        Expected_text = "Enable this option to provide Import Export Code of the Customer/Supplier"
        if IEC_text_locator_element.text == Expected_text:
            print("IEC  text and Excepted text are equal")
        else:
            print("IEC text and Excepted text are  not equal")
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

    def check_again_alias_and_description_feilds_displayed_after_preferences_click(self):
        check_alias_is_displaying_before_clicking_in_preferences_in_main_page1 = self.check_alias_is_displaying_before_clicking_in_preferences_in_main_page()
        if check_alias_is_displaying_before_clicking_in_preferences_in_main_page1.is_displayed():
            print("it is displayed after check box clicking in preferences")
        # CHECK ALIAS NAME AND LEDGER NAME ARE SAME
        check_alias_is_displaying_before_clicking_in_preferences_in_main_page1.send_keys("CESS-1")
        value = check_alias_is_displaying_before_clicking_in_preferences_in_main_page1.get_attribute("value")
        # LEDGER FEILD
        enter_text_in_input_feild1 = self.enter_text_in_input_feild()
        value1 = enter_text_in_input_feild1.get_attribute("value")
        for _ in value:
            enter_text_in_input_feild1.send_keys(Keys.BACKSPACE)
            time.sleep(0.2)
        enter_text_in_input_feild1.send_keys("CESS-1")
        value2 = enter_text_in_input_feild1.get_attribute("value")

        if value2 == value:
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
            error_message_of_duplicate_alias_text_in_ledger_name_locator = wait.until(
                EC.presence_of_element_located(self.error_message_of_duplicate_alias_text_in_ledger_name))

            if error_message_of_duplicate_alias_text_in_ledger_name_locator.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(
                    error_message_of_duplicate_alias_text_in_ledger_name_locator).perform()
                # Capture the text of the error message
                error_message_text = error_message_of_duplicate_alias_text_in_ledger_name_locator.get_attribute(
                    "aria-label")
                # Expected error message
                expected_error_message = "Ledger Name and alias cannot be the same"  # Replace with your expected error message
                if error_message_text == expected_error_message:
                    print("Validation error message matches the expected error message:", error_message_text)
                else:
                    print("Validation error message does not match the expected error message. Actual:",
                          error_message_text)
            else:
                print("validation message in alias feild for duplicate entry is not displayed")

    def description_feild_enter_more_than_100_characters(self):
        description_feild = self.check_description_feild_is_displaying_before_clicking_in_preferences_in_main_page()
        text = "Dinesh kumar@####123"
        description_feild.send_keys(text * 10)
        # ERROR MESSAGE FOR MORE THAN 100 CHARACTERS
        time.sleep(5)
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_for_description_feild_more_than_100_characters_locator = wait.until(
            EC.presence_of_element_located(self.error_message_for_description_feild_more_than_100_characters))

        if error_message_for_description_feild_more_than_100_characters_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_for_description_feild_more_than_100_characters_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_for_description_feild_more_than_100_characters_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "The maximum characters allowed is 100 characters."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in description feild more than 100 characters is not displayed")

    def click_on_features_element(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_features_button = wait.until(
            EC.presence_of_element_located(self.click_on_features))
        click_on_features_button.click()

    def placeholder_of_ledger_currency(self):
        try:
            wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
            ledger_currency_drop_down = wait.until(
                EC.presence_of_element_located(self.ledger_currency_drop_down))
            placeholder = ledger_currency_drop_down.get_attribute("placeholder")
            if placeholder is not None:
                print(f"the place holder is {placeholder}")
            else:
                print("the place holder not exists")
            return ledger_currency_drop_down
        except StaleElementReferenceException:
            pass

    def ledger_currency_drop_down_default_value(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        ledger_currency_drop_down_locator = wait.until(
            EC.presence_of_element_located(self.ledger_currency_drop_down))
        value = ledger_currency_drop_down_locator.get_attribute("value")
        Expected_value = "Indian Rupee"
        if Expected_value == value:
            print("Excepted value and value both are equal")
        else:
            print("both are not equal")

        ledger_currency_drop_down_locator.click()

    def select_currency_in_ledger_dropdown(self):
        try:
            placeholder_of_ledger_currency1 = self.placeholder_of_ledger_currency()
            wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
            All_elements_in_dropdown = wait.until(
                EC.presence_of_all_elements_located(self.Australian_dollar_button_ledger_currency_dropdown))
            # All_elements_in_dropdown[0].click()
            # time.sleep(2)
            # placeholder_of_ledger_currency1.click()
            # time.sleep(5)
            # All_elements_in_dropdown[3].click()
            # time.sleep(3)
            # placeholder_of_ledger_currency1.click()
            # time.sleep(5)
            # All_elements_in_dropdown[10].click()

            # Get the length of the list
            num_elements = len(All_elements_in_dropdown)
            # Generate a random index within the valid range of the list
            random_index = random.randint(0, num_elements - 1)
            # Click the element at the randomly generated index
            All_elements_in_dropdown[random_index].click()
        except (StaleElementReferenceException, TimeoutException):
            pass

    # def maintain_bill_by_bill_check_box(self):
    #     wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     maintain_bill_by_bill_check_box_locator = wait.until(
    #         EC.presence_of_element_located(self.click_on_maintain_bill_by_bill_check_box))
    #     if maintain_bill_by_bill_check_box_locator.is_selected():
    #         print("it is selected before clicked")
    #     else:
    #         maintain_bill_by_bill_check_box_locator.click()
    #         print("it is clicked and it is not in defaulty selected position")
    #
    # def maintain_bill_by_bill_text_locator(self):
    #     # maintain bill by bill text

    #     wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     maintain_bill_by_bill_text_locator = wait.until(
    #         EC.presence_of_element_located(self.maintain_bill_by_bill_text))
    #     Excepted_value = 'if "Bill by Bill" is enabled,they will be activated in "Vouchers" whenever this ledger is used.'
    #     if maintain_bill_by_bill_text_locator.text == Excepted_value:
    #         print(f"{maintain_bill_by_bill_text_locator} and {Excepted_value} are equal")
    #     else:
    #         print(f"{maintain_bill_by_bill_text_locator} and {Excepted_value} are not equal")

    def enable_cost_center_check_box(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        enable_cost_center_locator = wait.until(
            EC.presence_of_element_located(self.enable_cost_center))
        if enable_cost_center_locator.is_selected():
            print("enable cost center is selected before clicking")
        else:
            enable_cost_center_locator.click()
            print("enable  cost centers is selected clicked after  clicking")
        return enable_cost_center_locator

    def enable_cost_center_text_element(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        enable_cost_center_text_locator = wait.until(
            EC.presence_of_element_located(self.enable_cost_center_text))
        Expected_text = 'if"Cost Center" is enabled,they will activated in "Vouchers" whenever this ledger is used.'
        if enable_cost_center_text_locator.text == Expected_text:
            print(f"enable_cost_center_text_locator and Expected_text are equal")
        else:
            print(f"enable_cost_center_text_locator and Expected_text are not equal")

    # def enable_intrest_calculation(self):
    #     wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     Enable_intrest_calculation_check_box_locator = wait.until(
    #         EC.presence_of_element_located(self.Enable_intrest_calculation_check_box))
    #     if Enable_intrest_calculation_check_box_locator.is_selected():
    #         print(f"{Enable_intrest_calculation_check_box_locator} is selected before clicked")
    #     else:
    #         Enable_intrest_calculation_check_box_locator.click()
    #         print(f"{Enable_intrest_calculation_check_box_locator} is selected after clicked")
    #
    # def enable_intrest_calculation_text(self):
    #     wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     Enable_intrest_calculation_check_box_locator = wait.until(
    #         EC.presence_of_element_located(self.Enable_intrest_calculation_check_box_text))
    #     Expected_text = "If “Interest Calculation” is enabled, Kitaab offers the ‘Auto-Calculation’ which is useful for the delayed payments."
    #     if Enable_intrest_calculation_check_box_locator == Expected_text:
    #         print(f"{Enable_intrest_calculation_check_box_locator} and {Expected_text} are equal")
    #     else:
    #         print(f"{Enable_intrest_calculation_check_box_locator} and {Expected_text} are not equal")

    def Type_of_ledger_drop_down_element(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
            Type_of_ledger_drop_down_locator = wait.until(
                EC.presence_of_element_located(self.Type_of_ledger_drop_down))

            placeholder = Type_of_ledger_drop_down_locator.get_attribute("placeholder")
            Expected_placeholder = "Credit Limit"
            if placeholder is not None:
                if placeholder == Expected_placeholder:
                    print(f"'placeholder' and 'Expected_placeholder' are equal")
                else:
                    print(f"'placeholder' and 'Expected_placeholder' are not equal")
            else:
                print(f"'placeholder' does not exist")
            time.sleep(5)
            Type_of_ledger_drop_down_locator.click()
            return Type_of_ledger_drop_down_locator
        except (TimeoutException, AttributeError):
            pass

    def type_of_ledger_drop_down_list_element(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
            Type_of_ledger_drop_down_locator1 = wait.until(
                EC.presence_of_all_elements_located(self.type_of_ledger_drop_down_list))
            frd_list = ["Not Applicable", "Invoice Rounding"]
            # Type_of_ledger_drop_down_locator1 = Type_of_ledger_drop_down_locator1.text
            for element in Type_of_ledger_drop_down_locator1:
                element_text = element.text
                if any(item in element_text for item in frd_list):
                    print(f"elements in:,'Type_of_ledger_drop_down_locator1' and 'frd_list' are equal")
                else:
                    print(f"elements in:,'Type_of_ledger_drop_down_locator1' and 'frd_list' are not equal")
            wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
            not_applicable_in_type_of_ledger_locator = wait.until(
                EC.presence_of_element_located(self.not_applicable_in_type_of_ledger))
            not_applicable_in_type_of_ledger_locator.click()

        except Exception as e:
            print(f"Exception: {e}")
        #     pass

    def Method_of_rounding(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        method_of_rounding_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.method_of_rounding_drop_down))

        placeholder = method_of_rounding_drop_down_locator.get_attribute("placeholder")
        Expected_placeholder = "Credit Limit"
        if placeholder is not None:
            if placeholder == Expected_placeholder:
                print(f"'placeholder' and 'Expected_placeholder' are equal")
            else:
                print(f"'placeholder' and 'Expected_placeholder' are not equal")
        else:
            print(f"'placeholder' does not exist")
        time.sleep(5)
        method_of_rounding_drop_down_locator.click()
        return method_of_rounding_drop_down_locator

    def Method_of_rounding_list(self):
        try:
            wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
            method_of_rounding_drop_down_list_locator = wait.until(
                EC.presence_of_all_elements_located(self.method_of_rounding_drop_down_list))
            frd_list = ["Downward Rounding", "Upward Rounding", "Normal Rounding"]
            for element in method_of_rounding_drop_down_list_locator:
                element_text = element.text
                if any(item in element_text for item in frd_list):
                    print(f"elements in 'method_of_rounding_drop_down_list_locator' and 'frd_list' are equal")
                else:
                    print(f"elements in 'method_of_rounding_drop_down_list_locator' and 'frd_list' are not equal")

            # Not_Applicable_clicking_in_rounding_method = wait.until(
            #     EC.presence_of_element_located(self.not_applicable_method_in_method_of_rounding))
            # Not_Applicable_clicking_in_rounding_method.click()

            Type_of_ledger_drop_down_element = self.Type_of_ledger_drop_down_element()
            value = Type_of_ledger_drop_down_element.get_attribute("value")

            Method_of_rounding = self.Method_of_rounding()
            if value == "Not Applicable":
                if Method_of_rounding.is_enabled():
                    print(f"when value is not applicable it is in enable state and it is 'wrong'")
                else:
                    print(f"when value is not applicable it is in disabled state and it is 'True'")
            else:
                print("value is not 'Not Applicable'")

                # Invoice rounding
            Type_of_ledger_drop_down_element.click()

            wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_on_invoice_rounding_locator = wait.until(
                EC.presence_of_element_located(self.click_on_invoice_rounding))

            click_on_invoice_rounding_locator.click()

            if Type_of_ledger_drop_down_element.get_attribute("value") == "Invoice Rounding":
                if Method_of_rounding.is_enabled():
                    print(f"when 'invoice rounding' in first drop down and 'Method of rounding dropdown' is enabled")
                else:
                    print(f"when 'invoice rounding' in first drop down and 'Method of rounding dropdown' is disabled")
            else:
                print("Type of ledger attribute value is not 'Invoice Rounding'")
        except (StaleElementReferenceException, TimeoutException, ElementClickInterceptedException):
            pass

    def close_button_in_preferences_element(self):
        try:
            wait = WebDriverWait(self.driver, timeout=60, poll_frequency=3, ignored_exceptions=[TimeoutException])
            close_button_in_preferences_locator = wait.until(
                EC.element_to_be_clickable(self.close_button_in_preferences))
            # close_button_in_preferences_locator.click()
            max_attempts = 3
            for attempt in range(max_attempts):
                try:
                    self.driver.execute_script("arguments[0].click();", close_button_in_preferences_locator)
                    break  # If click succeeds, exit the loop
                except ElementClickInterceptedException:
                    print(f"Click intercepted. Retrying attempt {attempt + 1}/{max_attempts}.")
                    time.sleep(1)  # Wait for a short duration before retrying

            time.sleep(3)
        except (ElementClickInterceptedException, TimeoutException):
            pass

    def re_open_and_click_escape_button_to_close(self):
        click_prefrences_tab1 = self.click_prefrences_tab()
        self.driver.execute_script("arguments[0].click();", click_prefrences_tab1)
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

    def Tax_applicability_button_element(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        check_Tax_applicability_locator = wait.until(
            EC.element_to_be_clickable(self.Tax_applicability_button))
        self.driver.execute_script("arguments[0].click();", check_Tax_applicability_locator)
        # check_Tax_applicability_locator.click()
        return check_Tax_applicability_locator

    def close_and_open_with_alt(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        Tax_applicability_close_button_locator = wait.until(
            EC.element_to_be_clickable(self.Tax_applicability_close_button))
        self.driver.execute_script("arguments[0].click();", Tax_applicability_close_button_locator)
        # Tax_applicability_close_button_locator.click()
        time.sleep(3)
        return Tax_applicability_close_button_locator

    def reopen_with_alt(self):
        ActionChains(self.driver).key_down(Keys.ALT).send_keys('2').key_up(Keys.ALT).perform()

    def tax_applicability_list(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        list_in_tax_applicability_locator = wait.until(
            EC.presence_of_element_located(self.list_in_tax_applicability))
        frd_list = ["GST", "TDS", "TCS"]
        for element in list_in_tax_applicability_locator.text:
            if any(element == item for item in frd_list):
                print(f"elements in:,'list_in_tax_applicability_locator' and 'frd_list' are equal")
            else:
                print(f"elements in:,'list_in_tax_applicability_locator' and 'frd_list' are not equal")

    time.sleep(7)

    def GST_toggle_button_locator(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
            gst_toggle_button_element = wait.until(
                EC.element_to_be_clickable(self.gst_toggle_button))
            if gst_toggle_button_element.is_selected():
                print("it is defaulty selected before clicked")
            else:
                gst_toggle_button_element.click()
                print("it is defaulty selected after clicked")

            gst_toggle_button_element.click()
            time.sleep(2)
            actions = ActionChains(self.driver)
            actions.send_keys(Keys.SPACE).perform()
        except (ElementNotInteractableException, ElementClickInterceptedException):
            pass

    def name_feild_in_gst_in_tax_applicability_locator(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        name_feild_in_gst_in_tax_applicability_element = wait.until(
            EC.element_to_be_clickable(self.name_feild_in_gst_in_tax_applicability))
        name_feild_in_gst_in_tax_applicability_element.send_keys("P.Dinesh kumar")

    def Applicable_from_feild_in_tax_applicability(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        applicable_from_in_gst_in_tax_applicability_element = wait.until(
            EC.element_to_be_clickable(self.applicable_from_in_gst_in_tax_applicability))
        applicable_from_in_gst_in_tax_applicability_element.send_keys("10/12/1993")

        text_to_enter = applicable_from_in_gst_in_tax_applicability_element.get_attribute("value")
        for _ in text_to_enter:
            applicable_from_in_gst_in_tax_applicability_element.send_keys(Keys.BACKSPACE)
            time.sleep(0.2)
        time.sleep(3)
        # wrong input
        applicable_from_in_gst_in_tax_applicability_element.send_keys("10/21/1993")

    def hsn_code_in_gst_in_tax_applicability_element(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        hsn_code_in_gst_in_tax_applicability_element = wait.until(
            EC.element_to_be_clickable(self.hsn_code_in_gst_in_tax_applicability))
        hsn_code_in_gst_in_tax_applicability_element.send_keys("12345678")

    def taxability_dropdown_in_gst_in_Tax_applicability_locator(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        taxability_drop_down_in_gst_tax_applicability_element = wait.until(
            EC.element_to_be_clickable(self.taxability_drop_down_in_gst_tax_applicability))
        taxability_drop_down_in_gst_tax_applicability_element.click()
        return taxability_drop_down_in_gst_tax_applicability_element

    def taxability_drop_down_list_in_gst_in_tax_applicability(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        taxability_list_taxability_drop_down_elements = wait.until(
            EC.presence_of_all_elements_located(self.taxability_list_taxability_drop_down))
        time.sleep(5)
        num_elements = len(taxability_list_taxability_drop_down_elements)
        # Generate a random index within the valid range of the list
        random_index = random.randint(0, num_elements - 1)
        # Click the element at the randomly generated index
        taxability_list_taxability_drop_down_elements[random_index].click()

    # TDS
    def tds_clicking_locator(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
            tds_clicking_element = wait.until(
                EC.presence_of_element_located(self.tds_clicking))
            tds_clicking_element.click()
        except ElementClickInterceptedException:
            pass

    def TDS_toggle_button_locator(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
            tds_toggle_button_element = wait.until(
                EC.presence_of_element_located(self.tds_toggle_button))
            if tds_toggle_button_element.is_selected():
                print("it is defaulty selected before clicked")
            else:
                tds_toggle_button_element.click()
                print("it is defaulty selected after clicked")

            tds_toggle_button_element.click()
            time.sleep(3)
            actions = ActionChains(self.driver)
            actions.send_keys(Keys.SPACE).perform()
        except ElementNotInteractableException:
            pass

        # def nature_of_payment_drop_down_in_tds_locator(self):
        #     wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        #     nature_of_payment_drop_down_in_tds_element = wait.until(
        #         EC.presence_of_element_located(self.nature_of_payment_drop_down_in_tds))
        #     if nature_of_payment_drop_down_in_tds_element.is_selected():
        #         print("it is defaulty selected before clicked")
        #     else:
        #         nature_of_payment_drop_down_in_tds_element.click()
        #         print("it is defaulty selected after clicked")

        # def nature_of_payment_tds_create_new_button(self):
        #     try:
        #         wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        #         nature_of_payment_drop_down_in_tds_element = wait.until(
        #             EC.presence_of_element_located(self.nature_of_payment_drop_down_in_tds))
        #         nature_of_payment_drop_down_in_tds_element.send_keys("new")
        #         # dynamic_text = nature_of_payment_drop_down_in_tds_element.get_attribute("value")
        #         wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        #         nature_of_payment_drop_down_in_tds_create_button_locator = wait.until(
        #             EC.element_to_be_clickable(self.nature_of_payment_drop_down_in_tds_create_button))
        #         self.driver.execute_script("arguments[0].click();",
        #                                    nature_of_payment_drop_down_in_tds_create_button_locator)
        #         nature_of_payment_drop_down_in_tds_create_button_locator.click()
        #         time.sleep(7)
        #     except (TimeoutException, StaleElementReferenceException):
        #         pass

        #
        # def again_clicking_create_button(self):
        #     try:
        #         Click_CreateButton_On_MainPage1 = self.Click_CreateButton_On_MainPage()
        #         # WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(Click_CreateButton_On_MainPage1))
        #         self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage1)
        #         time.sleep(5)
        #         wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3,
        #                              ignored_exceptions=[Exception, TimeoutException])
        #         Click_masters_in_create_ledger_locator = wait.until(
        #             EC.presence_of_element_located(self.click_masters_in_create_ledger))
        #         Click_masters_in_create_ledger_locator.click()
        #     except StaleElementReferenceException:
        #         pass

        # def again_click_on_ledgers_tax_applicability(self):
        #     try:
        #         Click_on_ledgers_in_masters_in_create_ledger1 = self.Click_on_ledgers_in_masters_in_create_ledger()
        #         WebDriverWait(self.driver, 10).until(
        #             EC.element_to_be_clickable(Click_on_ledgers_in_masters_in_create_ledger1))
        #         self.driver.execute_script("arguments[0].click();", Click_on_ledgers_in_masters_in_create_ledger1)
        #         time.sleep(3)
        #
        #         select_undergroup1 = self.select_undergroup()
        #         select_undergroup1.click()
        #         time.sleep(5)
        #
        #         select_direct_income = self.click_direct_income_group_in_dropdown()
        #         select_direct_income.click()
        #     except (StaleElementReferenceException, TimeoutException):
        #         pass
        #     time.sleep(5)

        # def button_tax_applicability_click(self):
        #     try:
        #         wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        #         tax_applicability_second_locator = wait.until(
        #             EC.presence_of_element_located(self.Tax_applicability_button))
        #         tax_applicability_second_locator.click()
        #     except (AttributeError, StaleElementReferenceException, ElementNotInteractableException):
        #         pass
        #     time.sleep(5)
        self.pan_block_in_tds_applicability = (By.XPATH, '//input[@name="panNum" and @id="td2"]')
        self.error_message_for_invalid_pan = (
            By.XPATH, '//i[@aria-label="Invalid PAN" and @class="fi fi-br-info font-size-14"]')

    def Pan_block(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        tcs_button_click_element = wait.until(
            EC.presence_of_element_located(self.tcs_button_click))
        tcs_button_click_element.send_keys("AAACM4567F")
        time.sleep(3)
        tcs_button_click_element.send_keys(Keys.END)  # Move cursor to the end
        tcs_button_click_element.send_keys(Keys.SHIFT + Keys.HOME)  # Select all text
        tcs_button_click_element.send_keys(Keys.DELETE)

        for i in range(0, 10):
            pan_value = "AAACM4567F"
            tcs_button_click_element.send_keys(pan_value)

            error_message_for_invalid_pan_error = wait.until(
                EC.presence_of_element_located(self.error_message_for_invalid_pan))

            if error_message_for_invalid_pan_error.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(
                    error_message_for_invalid_pan_error).perform()
                # Capture the text of the error message
                error_message_text = error_message_for_invalid_pan_error.get_attribute(
                    "aria-label")
                # Expected error message
                expected_error_message = "Invalid pan"  # Replace with your expected error message
                if error_message_text == expected_error_message:
                    print("Validation error message matches the expected error message:", error_message_text)
                else:
                    print("Validation error message does not match the expected error message. Actual:",
                          error_message_text)
            else:
                print("validation message in pan input feild is not displayed")
        # CHECK SPECIAL CHARACTERS ALLOWING
        tcs_button_click_element.send_keys(Keys.END)  # Move cursor to the end
        tcs_button_click_element.send_keys(Keys.SHIFT + Keys.HOME)  # Select all text
        tcs_button_click_element.send_keys(Keys.DELETE)

        Pan_value_special_characters = "AAACM4567@"
        tcs_button_click_element.send_keys(Pan_value_special_characters)

        # MORE THAN 10 CHARACTERS
        tcs_button_click_element.send_keys(Keys.END)  # Move cursor to the end
        tcs_button_click_element.send_keys(Keys.SHIFT + Keys.HOME)  # Select all text
        tcs_button_click_element.send_keys(Keys.DELETE)

        pan_value_more_than_10_characters = "AAACM4567F^&"
        tcs_button_click_element.send_keys(pan_value_more_than_10_characters)

    def TCS_button_clicking(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
            tcs_button_click_element = wait.until(
                EC.element_to_be_clickable(self.tcs_button_click))
            self.driver.execute_script("arguments[0].click();", tcs_button_click_element)
            # tcs_button_click_element.click()
        except (StaleElementReferenceException, ElementNotInteractableException):
            pass

    def tcs_toggle_button_locator(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        tcs_toggle_button_element = wait.until(
            EC.presence_of_element_located(self.tcs_toggle_button))
        tcs_toggle_button_element.click()
        time.sleep(3)
        tcs_toggle_button_element.click()
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.SPACE).perform()

    def check_nature_of_goods_text_element(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
            tcs_nature_of_goods_text_element = wait.until(
                EC.presence_of_element_located(self.tcs_nature_of_goods_text))
            Expected_text = "Nature of Goods"
            if tcs_nature_of_goods_text_element.text == Expected_text:
                print(f"Tcs text is 'nature of goods' is same as 'Expected_text'")
            else:
                print(f"Tcs text is 'nature of goods' is not same as 'Expected_text'")
        except StaleElementReferenceException:
            pass

    # def tcs_nature_of_goods_drop_down_click_element(self):
    #     try:
    #         wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #         tcs_nature_of_goods_drop_down_click_locator = wait.until(
    #             EC.presence_of_element_located(self.tcs_nature_of_goods_drop_down_click))
    #         tcs_nature_of_goods_drop_down_click_locator.send_keys("new")
    #         wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #         tcs_nature_of_goods_create_new_button_locator = wait.until(
    #             EC.presence_of_element_located(self.tcs_nature_of_goods_create_new_button))
    #         tcs_nature_of_goods_create_new_button_locator.click()
    #     except (AttributeError, StaleElementReferenceException, TimeoutException, ElementNotInteractableException):
    #         pass
    #     time.sleep(5)

    def again_close_the_tax_applicability(self):
        try:
            close_and_open_with_alt1 = self.close_and_open_with_alt()
            self.driver.execute_script("arguments[0].click();", close_and_open_with_alt1)
        except StaleElementReferenceException:
            pass

    # business information
    def click_on_business_information_element(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_business_information_locator = wait.until(
            EC.presence_of_element_located(self.click_on_business_information))
        click_on_business_information_locator.click()
        return click_on_business_information_locator

    def close_business_information_tab_element(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        close_business_information_tab_locator = wait.until(
            EC.element_to_be_clickable(self.close_business_information_tab))
        close_business_information_tab_locator.click()

    def click_business_information_tab_with_alt_3(self):
        actions = ActionChains(self.driver)
        actions.key_down(Keys.ALT).send_keys('3').key_up(Keys.ALT).perform()

    def business_information_main_blocks_list(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        business_information_elements_list_elements = wait.until(
            EC.presence_of_all_elements_located(self.business_information_elements_list))
        frd_list = ["Banking", "Contact Persons"]
        for element in business_information_elements_list_elements:
            element_text = element.text
            if any(item in element_text for item in frd_list):
                print(f"elements in business_information_elements_list_elements and frd_list are equal")
            else:
                print(f"elements in business_information_elements_list_elements and frd_list are not equal")

    def click_on_banking_in_business_information(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_banking_button_locator = wait.until(
            EC.presence_of_element_located(self.click_on_banking_button))
        click_on_banking_button_locator.click()

    # def keyboard_navigation(self):
    #
    #     # wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     # click_on_name_feild_in_banking_in_business_information_locator = wait.until(
    #     #     EC.element_to_be_clickable(self.click_on_name_feild_in_banking_in_business_information))
    #     # click_on_name_feild_in_banking_in_business_information_locator.send_keys(Keys.TAB)
    #     # time.sleep(5)
    #     # click_on_name_feild_in_banking_in_business_information_locator.click()
    #     wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     keyboard_navigation_elements = wait.until(
    #         EC.presence_of_all_elements_located(self.list_of_elements_in_banking_for_keyboard_navigation))
    #     for input_field in keyboard_navigation_elements:
    #         input_field.click()
    #         input_field.send_keys(Keys.TAB)
    #         time.sleep(2)

    def name_feild(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_name_feild_in_banking_in_business_information_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_name_feild_in_banking_in_business_information))
        actions = ActionChains(self.driver)
        actions.move_by_offset(100, 200)
        actions.click().perform()

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_of_empty_name_feild = wait.until(
            EC.presence_of_element_located(self.error_message_of_name_empty_feild))

        if error_message_of_empty_name_feild.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_of_empty_name_feild).perform()
            # Capture the text of the error message
            error_message_text = error_message_of_empty_name_feild.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Please enter account holders name"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Transcation Type is not displayed")

        text_to_enter = "Dineshkumar12344$$$$$$$$$@@@@@@@"
        click_on_name_feild_in_banking_in_business_information_locator.send_keys(text_to_enter)
        time.sleep(3)
        for _ in text_to_enter:
            click_on_name_feild_in_banking_in_business_information_locator.send_keys(Keys.BACKSPACE)
            time.sleep(0.1)

        # 50 characters
        text = "Dineshkumar"
        click_on_name_feild_in_banking_in_business_information_locator.send_keys(text * 6)

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_of_name_more_than_50_in_banking_in_business_information_locator = wait.until(
            EC.presence_of_element_located(self.error_message_of_name_more_than_50_in_banking_in_business_information))

        if error_message_of_name_more_than_50_in_banking_in_business_information_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_of_name_more_than_50_in_banking_in_business_information_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_of_name_more_than_50_in_banking_in_business_information_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Maximum characters"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Transcation Type is not displayed")
        text_to_enter = click_on_name_feild_in_banking_in_business_information_locator.get_attribute("value")

        for _ in text_to_enter:
            click_on_name_feild_in_banking_in_business_information_locator.send_keys(Keys.BACKSPACE)
            time.sleep(0.1)
        click_on_name_feild_in_banking_in_business_information_locator.send_keys("Dinesh")

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        return click_on_name_feild_in_banking_in_business_information_locator

    def Account_number_feild(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        Account_number_in_banking_in_business_information_element = wait.until(
            EC.presence_of_element_located(self.Account_number_in_banking_in_business_information))
        active_element = self.driver.switch_to.active_element

        if active_element == Account_number_in_banking_in_business_information_element:
            print("Focus successfully moved to Account_number_in_banking_in_business_information_element")
        else:
            print("Focus did not move to Account_number_in_banking_in_business_information_element")

        placeholder = Account_number_in_banking_in_business_information_element.get_attribute("placeholder")
        Expected_placeholder = "Account Number"
        if placeholder is not None:
            if placeholder == Expected_placeholder:
                print("both place holder and Excepted placeholder are equal")
            else:
                print("both place holder and Excepted placeholder are not equal")
        else:
            print("placeholder does not exist")

        text_to_enter = "Dineshkumar12344$$$$$$$$$@@@@@@@"
        Account_number_in_banking_in_business_information_element.send_keys(text_to_enter)
        time.sleep(3)

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_of_invalid_account_account_no_locator = wait.until(
            EC.presence_of_element_located(self.error_message_of_invalid_account_account_no))

        if error_message_of_invalid_account_account_no_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_of_invalid_account_account_no_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_of_invalid_account_account_no_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid Account Number"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Transcation Type is not displayed")

        # for _ in text_to_enter:
        #     Account_number_in_banking_in_business_information_element.send_keys(Keys.BACKSPACE)
        #     time.sleep(0.1)

        # 50 characters
        # text = "Dineshkumar"
        # Account_number_in_banking_in_business_information_element.send_keys(text * 6)
        #
        # wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        # error_message_of_name_more_than_50_in_banking_in_business_information_locator = wait.until(
        #     EC.presence_of_element_located(self.error_message_of_name_more_than_50_in_banking_in_business_information))
        #
        # if error_message_of_name_more_than_50_in_banking_in_business_information_locator.is_displayed():
        #     actions = ActionChains(self.driver)
        #     actions.move_to_element(
        #         error_message_of_name_more_than_50_in_banking_in_business_information_locator).perform()
        #     # Capture the text of the error message
        #     error_message_text = error_message_of_name_more_than_50_in_banking_in_business_information_locator.get_attribute(
        #         "aria-label")
        #     # Expected error message
        #     expected_error_message = "Maximum characters"  # Replace with your expected error message
        #     if error_message_text == expected_error_message:
        #         print("Validation error message matches the expected error message:", error_message_text)
        #     else:
        #         print("Validation error message does not match the expected error message. Actual:",
        #               error_message_text)
        # else:
        #     print("validation message in Transcation Type is not displayed")
        # time.sleep(5)
        # text_to_enter = Account_number_in_banking_in_business_information_element.get_attribute("value")
        # for _ in text_to_enter:
        #     Account_number_in_banking_in_business_information_element.send_keys(Keys.BACKSPACE)
        #     time.sleep(0.1)
        # Account_number_in_banking_in_business_information_element.send_keys("1234567")

    # def bank_name_in_banking_in_business_information(self):
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     bank_name_feild_in_business_information_locator = wait.until(
    #         EC.presence_of_element_located(self.bank_name_feild_in_business_information))
    #     text_enter = "Dineshkumar12345@@@@!!!!"
    #     bank_name_feild_in_business_information_locator.send_keys(text_enter)
    #
    #     for _ in text_enter:
    #         bank_name_feild_in_business_information_locator.send_keys(Keys.BACKSPACE)
    #         time.sleep(0.1)
    #
    #     text = "Dineshkumar123"
    #     bank_name_feild_in_business_information_locator.send_keys(text * 8)
    #     text_to_enter = bank_name_feild_in_business_information_locator.get_attribute("value")
    #     for _ in text_to_enter:
    #         bank_name_feild_in_business_information_locator.send_keys(Keys.BACKSPACE)
    #         time.sleep(0.1)
    #     bank_name_feild_in_business_information_locator.send_keys("SBI")
    #
    # def IFSC_code(self):
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     ifsc_in_banking_in_business_information_element = wait.until(
    #         EC.presence_of_element_located(self.ifsc_in_banking_in_business_information))
    #     IFSC_code_text = "SBIN0ASDFDF"
    #     ifsc_in_banking_in_business_information_element.send_keys(IFSC_code_text)
    #     value = ifsc_in_banking_in_business_information_element.get_attribute("value")
    #     pattern = re.compile(r'^[A-Za-z]{4}0[A-Za-z0-9]{6}$')
    #     if pattern.match(value):
    #         print("The IFSC code is valid")
    #     else:
    #         print("The IFSC code is not valid")
    #     return ifsc_in_banking_in_business_information_element

    # def error_alert_message_of_IFSC_code(self):
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     error_message_of_wrong_IFSC_code_element = wait.until(
    #         EC.presence_of_element_located(self.error_message_of_wrong_IFSC_code))
    #
    #     if error_message_of_wrong_IFSC_code_element.is_displayed():
    #         actions = ActionChains(self.driver)
    #         actions.move_to_element(error_message_of_wrong_IFSC_code_element).perform()
    #         # Capture the text of the error message
    #         error_message_text = error_message_of_wrong_IFSC_code_element.get_attribute("aria-label")
    #         # Expected error message
    #         expected_error_message = "Invalid IFSC code Must start with  4 alphabets, followed by 0 and 6 numbers/alphabets."  # Replace with your expected error message
    #         if error_message_text == expected_error_message:
    #             print("Validation error message matches the expected error message:", error_message_text)
    #         else:
    #             print("Validation error message does not match the expected error message. Actual:",
    #                   error_message_text)
    #     else:
    #         print("validation message in IFSC CODE is not displayed")
    #     # CLICK ON NO
    #     actions = ActionChains(self.driver)
    #     actions.send_keys(Keys.TAB).perform()
    #     time.sleep(5)
    #     switchingToPopUpWindow = self.driver.window_handles[-1]
    #     self.driver.switch_to.window(switchingToPopUpWindow)
    #
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     click_on_no_in_alert_message_in_ifsc_code_element = wait.until(
    #         EC.presence_of_element_located(self.click_on_no_in_alert_message_in_ifsc_code))
    #     click_on_no_in_alert_message_in_ifsc_code_element.click()
    #     # CLICK ON YES
    #     IFSC_code_locator = self.IFSC_code()
    #     IFSC_code_locator.send_keys("SBIN0WERTYU")
    #     time.sleep(3)
    #     actions = ActionChains(self.driver)
    #     actions.send_keys(Keys.TAB).perform()
    #
    #     switchingToPopUpWindow = self.driver.window_handles[-1]
    #     self.driver.switch_to.window(switchingToPopUpWindow)
    #     time.sleep(5)
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     click_yes_in_alert_message_locator = wait.until(
    #         EC.presence_of_element_located(self.click_yes_in_alert_message))
    #     click_yes_in_alert_message_locator.click()
    #     time.sleep(5)
    #     text_enter = IFSC_code_locator.get_attribute("value")
    #     for _ in text_enter:
    #         IFSC_code_locator.send_keys(Keys.BACKSPACE)
    #         time.sleep(0.1)
    #     IFSC_code_locator.send_keys("SBIN0123456")

    # def swift_code(self):
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     click_on_swift_code_locator = wait.until(
    #         EC.presence_of_element_located(self.click_on_swift_code))
    #     # alphanumeric less than 8
    #     length = "12AE"
    #     click_on_swift_code_locator.send_keys(length)
    #     length1 = click_on_swift_code_locator.get_attribute("value")
    #     if len(length1) < 8:
    #         wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #         error_message_in_swift_code_locator = wait.until(
    #             EC.presence_of_element_located(self.error_message_in_swift_code))
    #
    #         if error_message_in_swift_code_locator.is_displayed():
    #             actions = ActionChains(self.driver)
    #             actions.move_to_element(error_message_in_swift_code_locator).perform()
    #             # Capture the text of the error message
    #             error_message_text = error_message_in_swift_code_locator.get_attribute("aria-label")
    #             # Expected error message
    #             expected_error_message = "SWIFT codes can contain either 8 or 11 alphanumeric characters"  # Replace with your expected error message
    #             if error_message_text == expected_error_message:
    #                 print("Validation error message matches the expected error message:", error_message_text)
    #             else:
    #                 print("Validation error message does not match the expected error message. Actual:",
    #                       error_message_text)
    #         else:
    #             print("validation message in Transcation Type is not displayed")
    #     else:
    #         print("input value in swift code is greater than 8")
    #
    #     for _ in length:
    #         click_on_swift_code_locator.send_keys(Keys.BACKSPACE)
    #         time.sleep(0.1)
    #
    #     # alphanumeric 8
    #     length = "Asd12345"
    #     click_on_swift_code_locator.send_keys(length)
    #     length1 = click_on_swift_code_locator.get_attribute("value")
    #
    #     if len(length1) == '8':
    #         print("value is alphanumeric and characters are 8 ")
    #     else:
    #         print("value is alphanumeric and characters are not 8")
    #
    #     for _ in length:
    #         click_on_swift_code_locator.send_keys(Keys.BACKSPACE)
    #         time.sleep(0.1)
    #
    #     # alphanumeric and >8 and <11
    #     length = "Asd1234591"
    #     click_on_swift_code_locator.send_keys(length)
    #     if 8 < len(length) < 11:
    #         wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #         error_message_in_swift_code_locator = wait.until(
    #             EC.presence_of_element_located(self.error_message_in_swift_code))
    #
    #         if error_message_in_swift_code_locator.is_displayed():
    #             actions = ActionChains(self.driver)
    #             actions.move_to_element(error_message_in_swift_code_locator).perform()
    #             # Capture the text of the error message
    #             error_message_text = error_message_in_swift_code_locator.get_attribute("aria-label")
    #             # Expected error message
    #             expected_error_message = "SWIFT codes can contain either 8 or 11 alphanumeric characters"  # Replace with your expected error message
    #             if error_message_text == expected_error_message:
    #                 print("Validation error message matches the expected error message:", error_message_text)
    #             else:
    #                 print("Validation error message does not match the expected error message. Actual:",
    #                       error_message_text)
    #         else:
    #             print("Validation message in Transcation Type is not displayed")
    #     else:
    #         print("Input value in swift code should be exactly 8 characters or 11 characters")
    #
    #     for _ in length:
    #         click_on_swift_code_locator.send_keys(Keys.BACKSPACE)
    #         time.sleep(0.1)
    #
    #     # alphanumeric >11
    #
    #     length = "Asd1234591AS"
    #     click_on_swift_code_locator.send_keys(length)
    #     if len(length) > 11:
    #         wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #         error_message_in_swift_code_locator = wait.until(
    #             EC.presence_of_element_located(self.error_message_in_swift_code))
    #
    #         if error_message_in_swift_code_locator.is_displayed():
    #             actions = ActionChains(self.driver)
    #             actions.move_to_element(error_message_in_swift_code_locator).perform()
    #             # Capture the text of the error message
    #             error_message_text = error_message_in_swift_code_locator.get_attribute("aria-label")
    #             # Expected error message
    #             expected_error_message = "SWIFT codes can contain either 8 or 11 alphanumeric characters"  # Replace with your expected error message
    #             if error_message_text == expected_error_message:
    #                 print("Validation error message matches the expected error message:", error_message_text)
    #             else:
    #                 print("Validation error message does not match the expected error message. Actual:",
    #                       error_message_text)
    #         else:
    #             print("Validation message in Transcation Type is not displayed")
    #     else:
    #         print("Input value in swift code should be not more 11 characters")
    #     return click_on_swift_code_locator
    #
    # def special_characters_in_all_scenarios(self):
    #     swift_code = self.swift_code()
    #     # alphanumeric with special characters 8
    #     length = "Asd1@#45"
    #     swift_code.send_keys(length)
    #     length1 = swift_code.get_attribute("value")
    #
    #     if any(not char.isalnum() and not char.isspace() for char in length1):
    #         wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #         error_message_for_special_characters_in_swift_code_locator = wait.until(
    #             EC.presence_of_element_located(self.error_message_for_special_characters_in_swift_code))
    #
    #         if error_message_for_special_characters_in_swift_code_locator.is_displayed():
    #             actions = ActionChains(self.driver)
    #             actions.move_to_element(error_message_for_special_characters_in_swift_code_locator).perform()
    #             # Capture the text of the error message
    #             error_message_text = error_message_for_special_characters_in_swift_code_locator.get_attribute(
    #                 "aria-label")
    #             # Expected error message
    #             expected_error_message = "Invalid swift code"  # Replace with your expected error message
    #             if error_message_text == expected_error_message:
    #                 print("Validation error message matches the expected error message:", error_message_text)
    #             else:
    #                 print("Validation error message does not match the expected error message. Actual:",
    #                       error_message_text)
    #         else:
    #             print("Validation message in Transcation Type is not displayed")
    #     else:
    #         print("Input value in swift code should be exactly 8 characters or 11 characters")
    #
    #         print("characters should not contain special characters")
    #     time.sleep(4)
    #     text_enter = swift_code.get_attribute("value")
    #     for _ in text_enter:
    #         swift_code.send_keys(Keys.BACKSPACE)
    #         time.sleep(0.1)
    #     swift_code.send_keys("SBIN0WET")
    #
    #     actions = ActionChains(self.driver)
    #     actions.send_keys(Keys.ESCAPE).perform()
    #
    # def click_on_upi_id_list_button_in_banking_business_information(self):
    #     wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
    #     check_upi_id_hidden_bar = wait.until(
    #         EC.presence_of_element_located(self.click_on_upi_id_hidden_icon))
    #     check_upi_id_hidden_bar.click()
    #     time.sleep(3)
    #     check_upi_id_hidden_bar.click()
    #     time.sleep(2)
    #     check_upi_id_hidden_bar.click()
    #
    # def upi_id_input_box(self):
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     upi_id_input_box_in_banking_locator = wait.until(
    #         EC.presence_of_element_located(self.upi_id_input_box_in_banking))
    #     upi_id_input_box_in_banking_locator.send_keys("123456789111111111")
    #     # Add Another upi id
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     add_another_upi_id_button_locator = wait.until(
    #         EC.presence_of_element_located(self.add_another_upi_id_button))
    #     add_another_upi_id_button_locator.click()

    # def beneficiary_code(self):
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     click_on_beneficiary_code_locator = wait.until(
    #         EC.presence_of_element_located(self.click_on_beneficiary_code))
    #     click_on_beneficiary_code_locator.click()
    #     time.sleep(5)
    #     # ADD BENEFICIARY AND ADD NEW LEDGER AND DELETE LEDGER
    #     # ALLOW ALPHANUMERIC AND SPECIAL CHARACTERS UPTO 50
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     beneficiary_code_in_beneficiary_code_in_banking_in_business_information_locator = wait.until(
    #         EC.presence_of_element_located(
    #             self.beneficiary_code_in_beneficiary_code_in_banking_in_business_information))
    #     text = "dinesh123@#"
    #     beneficiary_code_in_beneficiary_code_in_banking_in_business_information_locator.send_keys(text * 6)
    #     # DELETE BENEFICIARY CODE
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     delete_button_in_beneficiary_code_locator = wait.until(
    #         EC.element_to_be_clickable(
    #             self.delete_button_in_beneficiary_code))
    #     actions = ActionChains(self.driver)
    #     actions.move_to_element(delete_button_in_beneficiary_code_locator).perform()
    #     delete_button_in_beneficiary_code_locator.click()
    #     # ADD NEW LEDGER IN BENEFICIARY CODE
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     add_add_new_ledger_in_beneficiary_code_in_banking_in_business_information_locator = wait.until(
    #         EC.presence_of_element_located(
    #             self.add_add_new_ledger_in_beneficiary_code_in_banking_in_business_information))
    #     add_add_new_ledger_in_beneficiary_code_in_banking_in_business_information_locator.click()
    #     # ledger dropdown
    #     wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
    #     ledger_dropdown_in_beneficiary_in_banking_in_business_information_locator = wait.until(
    #         EC.presence_of_element_located(self.ledger_dropdown_in_beneficiary_in_banking_in_business_information))
    #     ledger_dropdown_in_beneficiary_in_banking_in_business_information_locator.click()
    #     time.sleep(3)
    #     ledger_drop_down_list_in_beneficiary = wait.until(
    #         EC.presence_of_all_elements_located(self.ledger_list_in_beneficiary_dropdown))
    #     print(len(ledger_drop_down_list_in_beneficiary))
    #     time.sleep(5)
    #     # actual ledger list
    #     actions = ActionChains(self.driver)
    #     actions.send_keys(Keys.ESCAPE).perform()
    #
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     click_on_kitaab_image_locator = wait.until(
    #         EC.presence_of_element_located(self.click_on_kitaab_image))
    #     click_on_kitaab_image_locator.click()
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     click_on_ledgers_for_ledgers_list_locator = wait.until(
    #         EC.presence_of_element_located(self.click_on_ledgers_for_ledgers_list))
    #     click_on_ledgers_for_ledgers_list_locator.click()
    #     #         list of 300 ledgers
    #     #         wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     #         click_on_first_50_ledgers_list_locator = wait.until(
    #     #             EC.presence_of_all_elements_located(self.click_on_first_50_ledgers_list))
    #     #         wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     #         five_pages_no_s_list_in_ledgers_list_locator = wait.until(
    #     #             EC.presence_of_all_elements_located(self.five_pages_no_s_list_in_ledgers_list))
    #     all_ledger_elements = []
    #     for page_number in range(0, 32):  # Assuming you have five pages
    #         # Click on the element in the first loop
    #         wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #         click_on_first_50_ledgers_list_locator = wait.until(
    #             EC.presence_of_all_elements_located(self.click_on_first_50_ledgers_list))
    #
    #         # Perform actions on elements in the first loop (example: click)
    #         for element in click_on_first_50_ledgers_list_locator:
    #             print(element.text)
    #         all_ledger_elements.extend(click_on_first_50_ledgers_list_locator)
    #         # Click on the next page element in the second loop
    #         five_pages_no_s_list_in_ledgers_list_locator = wait.until(
    #             EC.presence_of_all_elements_located(self.five_pages_no_s_list_in_ledgers_list))
    #
    #         # Perform actions on elements in the second loop (example: click on the next page)
    #         for element in five_pages_no_s_list_in_ledgers_list_locator:
    #             element.click()
    #
    #         if any(item in all_ledger_elements for item in ledger_drop_down_list_in_beneficiary):
    #             print("elements in:ledgers list and ledger_drop_down_list_in_beneficiary are equal")
    #         else:
    #             print("elements in:ledgers list and ledger_drop_down_list_in_beneficiary are not equal")
    #
    # def click_create_button_again(self):
    #     try:
    #         Click_CreateButton_On_MainPage1 = self.Click_CreateButton_On_MainPage()
    #         Click_CreateButton_On_MainPage1.click()
    #     except ElementClickInterceptedException:
    #         pass
    #     time.sleep(5)
    #
    # def click_masters_again(self):
    #     Click_masters_in_create_ledger1 = self.Click_masters_in_create_ledger()
    #     Click_masters_in_create_ledger1.click()
    #
    # def click_ledgers_again(self):
    #     wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     Click_on_ledgers_locator = wait.until(
    #         EC.presence_of_element_located(self.click_on_ledgers_in_masters_in_create_ledger))
    #     try:
    #         Click_on_ledgers_locator.click()
    #     except (ElementClickInterceptedException, StaleElementReferenceException):
    #         pass
    #     time.sleep(4)
    #
    # def click_undergroup_again(self):
    #     try:
    #         select_undergroup = self.select_undergroup()
    #         select_undergroup.click()
    #     except (StaleElementReferenceException, AttributeError):
    #         pass
    #
    # def select_direct_income_again(self):
    #     try:
    #         click_direct_income = self.click_direct_income_group_in_dropdown()
    #         click_direct_income.click()
    #     except (StaleElementReferenceException, AttributeError):
    #         pass
    #
    #     self.click_again_on_business_information_locator = (
    #         By.XPATH, '//span[normalize-space(text())="Business Information"]')

    # def click_again_on_business_information(self):
    #     max_retries = 3
    #
    #     for _ in range(max_retries):
    #         try:
    #             wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
    #             click_again_on_business_information_locator_element = wait.until(
    #                 EC.presence_of_element_located(self.click_again_on_business_information_locator))
    #             click_again_on_business_information_locator_element.click()
    #             break  # Break out of the loop if the click is successful
    #         except (StaleElementReferenceException, ElementNotInteractableException):
    #             print("StaleElementReferenceException. Retrying...")
    #
    #     else:
    #         print(f"Max retries ({max_retries}) reached without successful click.")
    #
    # time.sleep(5)
    #
    # def contact_persons_in_banking_in_business_information(self):
    #     try:
    #         wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
    #         click_on_contact_persons_in_banking_locator = wait.until(
    #             EC.presence_of_element_located(self.click_on_contact_persons_in_banking_in_business_information))
    #         click_on_contact_persons_in_banking_locator.click()
    #         time.sleep(4)
    #     except ElementNotInteractableException:
    #         pass

    # def salutation_in_contact_persons_in_banking_business_information(self):
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     click_on_salutation_dropdown_in_contact_persons_in_business_information_locator = wait.until(
    #         EC.presence_of_element_located(
    #             self.click_on_salutation_dropdown_in_contact_persons_in_business_information))
    #     click_on_salutation_dropdown_in_contact_persons_in_business_information_locator.click()
    #
    #     # list in salutation dropdown
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     list_on_salutation_items_in_banking_in_business_information_locator = wait.until(
    #         EC.presence_of_all_elements_located(
    #             self.list_on_salutation_items_in_banking_in_business_information))
    #     frd_list = ["Mr.", "Miss", "Mrs."]
    #     for element in list_on_salutation_items_in_banking_in_business_information_locator:
    #         element_text = element.text
    #         if any(item in element_text for item in frd_list):
    #             print("salutation items and frd list are equal")
    #         else:
    #             print("salutation items and frd list are not equal")
    #     list_on_salutation_items_in_banking_in_business_information_locator[1].click()
    #     # click_on_salutation_dropdown_in_contact_persons_in_business_information_locator.click()
    #     # for element in list_on_salutation_items_in_banking_in_business_information_locator:
    #     #     print(element.text)
    #     #     time.sleep(2)
    #     #     element.click()
    #     #     time.sleep(3)
    #     #     click_on_salutation_dropdown_in_contact_persons_in_business_information_locator.click()
    #
    # def Enter_full_name(self):
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     full_name_in_contact_persons_in_business_information_locator = wait.until(
    #         EC.presence_of_element_located(
    #             self.full_name_in_contact_persons_in_business_information))
    #     full_name_in_contact_persons_in_business_information_locator.send_keys("P.Dinesh kumar#@123 ")
    #
    # def designation_in_contact_persons_in_banking_in_business_information(self):
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     designation_feild_in_contact_persons_in_business_information_locator = wait.until(
    #         EC.presence_of_element_located(
    #             self.designation_feild_in_contact_persons_in_business_information))
    #     designation_feild_in_contact_persons_in_business_information_locator.send_keys("P.Dinesh kumar#@123")
    #
    # def Email_feild_in_contact_persons_in_banking(self):
    #     wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
    #     email_in_contact_persons_in_business_information_locator = wait.until(
    #         EC.presence_of_element_located(
    #             self.email_in_contact_persons_in_business_information))
    #     email_in_contact_persons_in_business_information_locator.send_keys("Dinesh")
    #
    #     actions = ActionChains(self.driver)
    #     actions.send_keys(Keys.TAB).perform()
    #
    #     wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     error_message_of_wrong_email_locator = wait.until(
    #         EC.presence_of_element_located(self.error_message_of_wrong_email))
    #
    #     if error_message_of_wrong_email_locator.is_displayed():
    #         actions = ActionChains(self.driver)
    #         actions.move_to_element(error_message_of_wrong_email_locator).perform()
    #         # Capture the text of the error message
    #         error_message_text = error_message_of_wrong_email_locator.get_attribute(
    #             "aria-label")
    #         # Expected error message
    #         expected_error_message = "Enter a valid email"  # Replace with your expected error message
    #         if error_message_text == expected_error_message:
    #             print("Validation error message matches the expected error message:", error_message_text)
    #         else:
    #             print("Validation error message does not match the expected error message. Actual:",
    #                   error_message_text)
    #     else:
    #         print("validation message in Transaction Type is not displayed")
    #
    #     email_in_contact_persons_in_business_information_locator.send_keys(".pentakota")
    #     wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     error_message_of_wrong_email_locator = wait.until(
    #         EC.presence_of_element_located(self.error_message_of_wrong_email))

    #     if error_message_of_wrong_email_locator.is_displayed():
    #         actions = ActionChains(self.driver)
    #         actions.move_to_element(error_message_of_wrong_email_locator).perform()
    #         # Capture the text of the error message
    #         error_message_text = error_message_of_wrong_email_locator.get_attribute(
    #             "aria-label")
    #         # Expected error message
    #         expected_error_message = "Enter a valid email"  # Replace with your expected error message
    #         if error_message_text == expected_error_message:
    #             print("Validation error message matches the expected error message:", error_message_text)
    #         else:
    #             print("Validation error message does not match the expected error message. Actual:",
    #                   error_message_text)
    #     else:
    #         print("validation message in Transaction Type is not displayed")
    #     email_in_contact_persons_in_business_information_locator.send_keys("Dineshkumar.pentakota@gmail.com")
    #     text_enter = email_in_contact_persons_in_business_information_locator.get_attribute("value")
    #     # another domain email
    #     for _ in text_enter:
    #         email_in_contact_persons_in_business_information_locator.send_keys(Keys.BACKSPACE)
    #         time.sleep(0.1)
    #     email_in_contact_persons_in_business_information_locator.send_keys("devuser@lotusinsights.in")
    #
    # def mobile_in_contact_persons_in_business_information(self):
    #     wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     for length in range(1, 6):
    #         input_value = "1" * length
    #
    #         mobile_no_contact_persons_in_business_information_locator = wait.until(
    #             EC.presence_of_element_located(self.mobile_no_contact_persons_in_business_information))
    #         mobile_no_contact_persons_in_business_information_locator.send_keys(input_value)
    #
    #         # error message for for 3 input values
    #         wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #         error_message_for_wrong_mobile_number_element = wait.until(
    #             EC.presence_of_element_located(self.error_message_for_wrong_mobile_number))
    #
    #         if error_message_for_wrong_mobile_number_element.is_displayed():
    #             actions = ActionChains(self.driver)
    #             actions.move_to_element(error_message_for_wrong_mobile_number_element).perform()
    #             # Capture the text of the error message
    #             error_message_text = error_message_for_wrong_mobile_number_element.get_attribute(
    #                 "aria-label")
    #             # Expected error message
    #             expected_error_message = "Invalid phone number"  # Replace with your expected error message
    #             if error_message_text == expected_error_message:
    #                 print("Validation error message matches the expected error message:", error_message_text)
    #             else:
    #                 print("Validation error message does not match the expected error message. Actual:",
    #                       error_message_text)
    #         else:
    #             print("validation message in mobile no. feild is not displayed")
    #         return mobile_no_contact_persons_in_business_information_locator
    #
    # def mobile_in_contact_persons_from_12_to_19(self):
    #     mobile_in_contact_persons_in_business_information_locator = self.mobile_in_contact_persons_in_business_information()
    #     for length in range(6, 20):
    #         input_value = "1" * length
    #         mobile_in_contact_persons_in_business_information_locator.send_keys(input_value)
    #
    # def mobile_in_contact_persons_from_20_to_after(self):
    #     mobile_in_contact_persons_in_business_information_locator = self.mobile_in_contact_persons_in_business_information()
    #     for length in range(20, 21):
    #         input_value = "1" * length
    #         mobile_in_contact_persons_in_business_information_locator.send_keys(input_value)
    #
    #     wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     error_message_for_more_than_50_characters_in_mobile_no = wait.until(
    #         EC.presence_of_element_located(self.error_message_for_wrong_mobile_number))
    #
    #     if error_message_for_more_than_50_characters_in_mobile_no.is_displayed():
    #         actions = ActionChains(self.driver)
    #         actions.move_to_element(error_message_for_more_than_50_characters_in_mobile_no).perform()
    #         # Capture the text of the error message
    #         error_message_text = error_message_for_more_than_50_characters_in_mobile_no.get_attribute(
    #             "aria-label")
    #         # Expected error message
    #         expected_error_message = "Invalid phone number"  # Replace with your expected error message
    #         if error_message_text == expected_error_message:
    #             print("Validation error message matches the expected error message:", error_message_text)
    #         else:
    #             print("Validation error message does not match the expected error message. Actual:",
    #                   error_message_text)
    #     else:
    #         print("validation message in mobile no. feild is not displayed")
    #     value = mobile_in_contact_persons_in_business_information_locator.get_attribute("value")
    #     for _ in value:
    #         mobile_in_contact_persons_in_business_information_locator.send_keys(Keys.BACKSPACE)
    #         time.sleep(0.1)
    #
    #     # International numbers
    #     mobile_in_contact_persons_in_business_information_locator.send_keys(+1234444444444444)
    #     wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     error_message_for_international_numbers = wait.until(
    #         EC.presence_of_element_located(self.error_message_for_wrong_mobile_number))
    #
    #     if error_message_for_international_numbers.is_displayed():
    #         print("error displayed even correct input is given")
    #     else:
    #         print("error not displayed even correct input is given")
    #     time.sleep(7)
    #
    # def work_phone_in_contact_persons_in_business_information(self):
    #     wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     for length in range(1, 6):
    #         input_value = "1" * length
    #
    #         work_phone_feild_in_banking_in_business_information_locator = wait.until(
    #             EC.presence_of_element_located(self.work_phone_feild_in_banking_in_business_information))
    #         work_phone_feild_in_banking_in_business_information_locator.send_keys(input_value)
    #
    #         # actions = ActionChains(self.driver)
    #         # actions.send_keys(Keys.TAB).perform()
    #
    #         # error message for for 3 input values
    #         wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #         error_message_for_wrong_mobile_number_element = wait.until(
    #             EC.presence_of_element_located(self.error_message_for_wrong_mobile_number))
    #
    #         if error_message_for_wrong_mobile_number_element.is_displayed():
    #             actions = ActionChains(self.driver)
    #             actions.move_to_element(error_message_for_wrong_mobile_number_element).perform()
    #             # Capture the text of the error message
    #             error_message_text = error_message_for_wrong_mobile_number_element.get_attribute(
    #                 "aria-label")
    #             # Expected error message
    #             expected_error_message = "Invalid phone number"  # Replace with your expected error message
    #             if error_message_text == expected_error_message:
    #                 print("Validation error message matches the expected error message:", error_message_text)
    #             else:
    #                 print("Validation error message does not match the expected error message. Actual:",
    #                       error_message_text)
    #         else:
    #             print("validation message in mobile no. feild is not displayed")
    #         return work_phone_feild_in_banking_in_business_information_locator
    #
    # def work_phone_in_contact_persons_from_12_to_19(self):
    #     work_phone_in_contact_persons_in_business_information_element = self.work_phone_in_contact_persons_in_business_information()
    #     for length in range(6, 20):
    #         input_value = "1" * length
    #         work_phone_in_contact_persons_in_business_information_element.send_keys(input_value)
    #
    # def work_phone_in_contact_persons_from_20_to_22(self):
    #     work_phone_in_contact_persons_in_business_information_element = self.work_phone_in_contact_persons_in_business_information()
    #     for length in range(20, 21):
    #         input_value = "1" * length
    #         work_phone_in_contact_persons_in_business_information_element.send_keys(input_value)
    #
    #     wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     error_message_for_more_than_50_characters_in_mobile_no = wait.until(
    #         EC.presence_of_element_located(self.error_message_for_wrong_mobile_number))
    #
    #     if error_message_for_more_than_50_characters_in_mobile_no.is_displayed():
    #         actions = ActionChains(self.driver)
    #         actions.move_to_element(error_message_for_more_than_50_characters_in_mobile_no).perform()
    #         # Capture the text of the error message
    #         error_message_text = error_message_for_more_than_50_characters_in_mobile_no.get_attribute(
    #             "aria-label")
    #         # Expected error message
    #         expected_error_message = "Invalid phone number"  # Replace with your expected error message
    #         if error_message_text == expected_error_message:
    #             print("Validation error message matches the expected error message:", error_message_text)
    #         else:
    #             print("Validation error message does not match the expected error message. Actual:",
    #                   error_message_text)
    #     else:
    #         print("validation message in mobile no. feild is not displayed")
    #     value = work_phone_in_contact_persons_in_business_information_locator.get_attribute("value")
    #     for _ in value:
    #         work_phone_in_contact_persons_in_business_information_locator.send_keys(Keys.BACKSPACE)
    #         time.sleep(0.1)
    #
    #     # International numbers
    #     work_phone_in_contact_persons_in_business_information_locator.send_keys(+1234444444444444)
    #     wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     error_message_for_international_numbers = wait.until(
    #         EC.presence_of_element_located(self.error_message_for_wrong_mobile_number))
    #
    #     if error_message_for_international_numbers.is_displayed():
    #         print("error displayed even correct input is given")
    #     else:
    #         print("error not displayed even correct input is given")
    #
    # def social_media_in_contact_details_in_business_information_Linked_in(self):
    #     wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     Linked_in_input_feild_in_business_information_locator = wait.until(
    #         EC.presence_of_element_located(self.Linked_in_input_feild_in_business_information))
    #
    #     # placeholder
    #     placeholder = Linked_in_input_feild_in_business_information_locator.get_attribute("placeholder")
    #     Expected_placeholder = "LinkedIn ID"
    #     if placeholder is not None:
    #         if placeholder == Expected_placeholder:
    #             print("both placeholder of excepted and actual are equal")
    #         else:
    #             print("both placeholder of excepted and actual are not equal")
    #     else:
    #         print("placeholder does not exist")
    #
    #     # alphanumeric special and any no. of characters
    #     Linked_in_input_feild_in_business_information_locator.send_keys("Dinesh123444@@@@@#######")
    #
    # def social_media_in_contact_details_in_business_information_facebook(self):
    #     wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     facebook_input_feild_in_banking_in_business_information_locator = wait.until(
    #         EC.presence_of_element_located(self.facebook_input_feild_in_banking_in_business_information))
    #
    #     # placeholder
    #     placeholder = facebook_input_feild_in_banking_in_business_information_locator.get_attribute("placeholder")
    #     Expected_placeholder = "Facebook"
    #     if placeholder is not None:
    #         if placeholder == Expected_placeholder:
    #             print("both placeholder of excepted and actual are equal")
    #         else:
    #             print("both placeholder of excepted and actual are not equal")
    #     else:
    #         print("placeholder does not exist")
    #
    #     # alphanumeric special and any no. of characters
    #     facebook_input_feild_in_banking_in_business_information_locator.send_keys("Dinesh123444@@@@@#######")
    #
    # def twitter_input_feild_in_banking_business_information(self):
    #     wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     twitter_input_feild_in_banking_in_business_information_locator = wait.until(
    #         EC.presence_of_element_located(self.twitter_input_feild_in_banking_in_business_information))
    #
    #     # placeholder
    #     placeholder = twitter_input_feild_in_banking_in_business_information_locator.get_attribute("placeholder")
    #     Expected_placeholder = "Twitter"
    #     if placeholder is not None:
    #         if placeholder == Expected_placeholder:
    #             print("both placeholder of excepted and actual are equal")
    #         else:
    #             print("both placeholder of excepted and actual are not equal")
    #     else:
    #         print("placeholder does not exist")
    #
    #     # alphanumeric special and any no. of characters
    #     twitter_input_feild_in_banking_in_business_information_locator.send_keys("Dinesh123444@@@@@#######")
    #
    # def instagram_input_feild_in_banking_in_business_information(self):
    #     wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     Instagram_input_feild_in_banking_in_business_information_locator = wait.until(
    #         EC.presence_of_element_located(self.Instagram_input_feild_in_banking_in_business_information))
    #
    #     # placeholder
    #     placeholder = Instagram_input_feild_in_banking_in_business_information_locator.get_attribute("placeholder")
    #     Expected_placeholder = "Instagram"
    #     if placeholder is not None:
    #         if placeholder == Expected_placeholder:
    #             print("both placeholder of excepted and actual are equal")
    #         else:
    #             print("both placeholder of excepted and actual are not equal")
    #     else:
    #         print("placeholder does not exist")
    #
    #     # alphanumeric special and any no. of characters
    #     Instagram_input_feild_in_banking_in_business_information_locator.send_keys("Dinesh123444@@@@@#######")

    # OPENING BALANCE
    def click_on_opening_bal_element_locator(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_opening_balance_element = wait.until(
            EC.element_to_be_clickable(self.click_on_opening_balance))
        self.driver.execute_script("arguments[0].click();", click_on_opening_balance_element)
        return click_on_opening_balance_element
        # click_on_opening_balance_element.click()

    def close_and_reopen_with_alt(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        close_button_in_opening_balance_element = wait.until(
            EC.element_to_be_clickable(self.close_button_in_opening_balance))
        self.driver.execute_script("arguments[0].click();", close_button_in_opening_balance_element)
        time.sleep(4)
        actions = ActionChains(self.driver)
        actions.key_down(Keys.ALT).send_keys('3').key_up(Keys.ALT).perform()

    def open_balance_value_input_feild_element(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        opening_balance_input_feild_locator = wait.until(
            EC.element_to_be_clickable(self.open_balance_value_input_feild))
        value = opening_balance_input_feild_locator.get_attribute("value")
        Expected_value = "0"
        if Expected_value == value:
            print("the default value is '0'")
        else:
            print("the default value is not '0'")

        time.sleep(3)
        opening_balance_input_feild_locator.send_keys("100")
        opening_balance_input_feild_locator.send_keys(Keys.END)  # Move cursor to the end
        opening_balance_input_feild_locator.send_keys(Keys.SHIFT + Keys.HOME)  # Select all text
        opening_balance_input_feild_locator.send_keys(Keys.DELETE)  # Delete the selected text
        # text_enter = opening_balance_input_feild_locator.get_attribute("value")
        # for _ in text_enter:
        #     opening_balance_input_feild_locator.send_keys(Keys.BACKSPACE)
        #     time.sleep(0.1)
        # time.sleep(3)
        return opening_balance_input_feild_locator

    def remaining_values_for_opening_balance_input(self):
        try:
            open_balance_value_input_feild_element1 = self.open_balance_value_input_feild_element()
            open_balance_value_input_feild_element1.send_keys("100000.00")
            text_enter = open_balance_value_input_feild_element1.get_attribute("value")
            for _ in text_enter:
                open_balance_value_input_feild_element1.send_keys(Keys.BACKSPACE)
                time.sleep(0.1)

            time.sleep(3)
            open_balance_value_input_feild_element1.send_keys("50")
            return open_balance_value_input_feild_element1
        except (StaleElementReferenceException, AttributeError):
            pass

    def opening_balance_input_value_unit_value(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        unit_value_selection_for_opening_balance_input_feild_locator = wait.until(
            EC.element_to_be_clickable(self.unit_value_selection_for_opening_balance_input_feild))
        unit_value_selection_for_opening_balance_input_feild_locator.click()
        return unit_value_selection_for_opening_balance_input_feild_locator

    def list_of_unit_values_elements(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        list_of_unit_values_in_opening_balance_locator = wait.until(
            EC.presence_of_all_elements_located(self.list_of_unit_values_in_opening_balance))
        frd_list = ["Dr", "Cr"]
        for element in list_of_unit_values_in_opening_balance_locator:
            element_text = element.text
            if any(item in element_text for item in frd_list):
                print(f"elements in 'list_of_unit_values_in_opening_balance_locator' and 'frd_list' are equal")
            else:
                print(f"elements in 'list_of_unit_values_in_opening_balance_locator' and 'frd_list' are not equal")
        time.sleep(5)
        num_elements = len(list_of_unit_values_in_opening_balance_locator)
        # Generate a random index within the valid range of the list
        random_index = random.randint(0, num_elements - 1)
        # Click the element at the randomly generated index
        list_of_unit_values_in_opening_balance_locator[random_index].click()
        return list_of_unit_values_in_opening_balance_locator

    def Bill_wise_break_up_text_and_below_text(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        bill_wise_break_up_text_locator = wait.until(
            EC.presence_of_element_located(self.bill_wise_break_up_text))
        Expected_value = "Bill wise Break - Up"
        text = bill_wise_break_up_text_locator.text
        if text == Expected_value:
            print("Bill wise break-up text and Expected value are same")
        else:
            print("Bill wise break-up text and Expected value are not same")

        time.sleep(5)
        below_text_of_bill_wise_break_up_text_locator = wait.until(
            EC.presence_of_element_located(self.below_text_of_bill_wise_break_up_text))
        Expected_value = "For above entered amount provide bill wise break-up"
        text1 = below_text_of_bill_wise_break_up_text_locator.text
        if Expected_value == text1:
            print("below text of bill wise break up and expected value are same")
        else:
            print("below text of bill wise break up and expected value are not same")

    def date_feild_in_bill_wise_break_up_table(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
            date_feild_in_bill_wise_break_up_table_locator_element = wait.until(
                EC.presence_of_element_located(self.date_feild_in_bill_wise_break_up_table_locator))
            date_feild_in_bill_wise_break_up_table_locator_element.send_keys("10/12/1991")
            date_feild_in_bill_wise_break_up_table_locator_element.send_keys(Keys.END)  # Move cursor to the end
            date_feild_in_bill_wise_break_up_table_locator_element.send_keys(Keys.SHIFT + Keys.HOME)  # Select all text
            date_feild_in_bill_wise_break_up_table_locator_element.send_keys(Keys.DELETE)  # Delete the selected text

            # text_enter = date_feild_in_bill_wise_break_up_table_locator_element.get_property("value")
            # for _ in text_enter:
            #     date_feild_in_bill_wise_break_up_table_locator_element.send_keys(Keys.BACKSPACE)
            #     time.sleep(0.1)
            # wrong input
            date_feild_in_bill_wise_break_up_table_locator_element.send_keys("10/23/1993")

        except (StaleElementReferenceException, TimeoutException):
            pass

    def name_feild_in_bill_wise_break_up_table_locator(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        name_feild_in_bill_wise_break_up_table_locator = wait.until(
            EC.presence_of_element_located(self.name_feild_in_bill_wise_break_up_table))
        text = "Dineshku@#$$1234"
        name_feild_in_bill_wise_break_up_table_locator.send_keys(text * 10)

        # error_message_for_more_than_50characters
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        error_message_for_name_feild_more_than_50_characters_locator = wait.until(
            EC.presence_of_element_located(self.error_message_for_name_feild_more_than_50_characters))

        if error_message_for_name_feild_more_than_50_characters_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_for_name_feild_more_than_50_characters_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_for_name_feild_more_than_50_characters_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Maximum characters"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in name feild is not displayed")

    def Due_date_input_feild_in_bill_wise_break_up(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        due_date_input_feild_in_bill_wise_break_up_locator = wait.until(
            EC.presence_of_element_located(self.due_date_input_feild_in_bill_wise_break_up))
        due_date_input_feild_in_bill_wise_break_up_locator.send_keys("10/12/1993")

        due_date_input_feild_in_bill_wise_break_up_locator.send_keys(Keys.END)  # Move cursor to the end
        due_date_input_feild_in_bill_wise_break_up_locator.send_keys(Keys.SHIFT + Keys.HOME)  # Select all text
        due_date_input_feild_in_bill_wise_break_up_locator.send_keys(Keys.DELETE)  # Delete the selected text

        due_date_input_feild_in_bill_wise_break_up_locator.send_keys("10/23/1993")

    def vertical_scroller_based_on_element(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
            cr_dr_text_for_vertical_scrolling_element = wait.until(
                EC.visibility_of_element_located(self.cr_dr_text_for_vertical_scrolling))
            self.driver.execute_script("arguments[0].scrollIntoView();", cr_dr_text_for_vertical_scrolling_element)
        except TimeoutException:
            pass

    def Amount_input_feild_in_bill_wise_break_up(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
            amount_in_input_feild_in_bill_wise_break_up_locator = wait.until(
                EC.presence_of_element_located(self.amount_in_input_feild_in_bill_wise_break_up))
            amount_in_input_feild_in_bill_wise_break_up_locator.send_keys("Dinesh12333@###")

            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
            error_message_for_wrong_input_amount_feild = wait.until(
                EC.presence_of_element_located(
                    self.error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up))

            if error_message_for_wrong_input_amount_feild.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(error_message_for_wrong_input_amount_feild).perform()
                # Capture the text of the error message
                error_message_text = error_message_for_wrong_input_amount_feild.get_attribute(
                    "aria-label")
                # Expected error message
                expected_error_message = "Invalid input"  # Replace with your expected error message
                if error_message_text == expected_error_message:
                    print("Validation error message matches the expected error message:", error_message_text)
                else:
                    print("Validation error message does not match the expected error message. Actual:",
                          error_message_text)
            else:
                print("validation message in name feild is not displayed")

            amount_in_input_feild_in_bill_wise_break_up_locator.send_keys(Keys.END)  # Move cursor to the end
            amount_in_input_feild_in_bill_wise_break_up_locator.send_keys(Keys.SHIFT + Keys.HOME)  # Select all text
            amount_in_input_feild_in_bill_wise_break_up_locator.send_keys(Keys.DELETE)  # Delete the selected text
            return amount_in_input_feild_in_bill_wise_break_up_locator
        except TimeoutException:
            pass

    def wrong_input_in_Amount1(self):
        # FOR WRONG INPUT
        try:
            Amount_input_feild_in_bill_wise_break_up1 = self.Amount_input_feild_in_bill_wise_break_up()
            Amount_input_feild_in_bill_wise_break_up1.send_keys("100.")

            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])

            error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up_locator = wait.until(
                EC.presence_of_element_located(
                    self.error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up))

            if error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up_locator.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(
                    error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up_locator).perform()
                # Capture the text of the error message
                error_message_text = error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up_locator.get_attribute(
                    "aria-label")
                # Expected error message
                expected_error_message = "Invalid input"  # Replace with your expected error message
                if error_message_text == expected_error_message:
                    print("Validation error message matches the expected error message:", error_message_text)
                else:
                    print("Validation error message does not match the expected error message. Actual:",
                          error_message_text)
            else:
                print("validation message in Amount feild is not displayed")
        except TimeoutException:
            pass

    # FOR WRONG DECIMAL VALUE(10.0000)
    def wrong_input2_in_Amount_feild(self):
        Amount_input_feild_in_bill_wise_break_up1 = self.Amount_input_feild_in_bill_wise_break_up()
        Amount_input_feild_in_bill_wise_break_up1.send_keys("000")
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])

        error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up_locator = wait.until(
            EC.presence_of_element_located(self.error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up))

        if error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid input"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Amount feild is not displayed")
        Amount_input_feild_in_bill_wise_break_up1.send_keys(Keys.END)  # Move cursor to the end
        Amount_input_feild_in_bill_wise_break_up1.send_keys(Keys.SHIFT + Keys.HOME)  # Select all text
        Amount_input_feild_in_bill_wise_break_up1.send_keys(Keys.DELETE)

    def negative_value_in_Amount_feild(self):
        # FOR NEGATIVE VALUE
        Amount_input_feild_in_bill_wise_break_up1 = self.Amount_input_feild_in_bill_wise_break_up()
        Amount_input_feild_in_bill_wise_break_up1.send_keys("-100")

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up_locator = wait.until(
            EC.presence_of_element_located(self.error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up))

        if error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid input"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Amount feild is not displayed")

    def error_for_empty_value(self):
        # FOR EMPTY VALUE
        Amount_input_feild_in_bill_wise_break_up1 = self.Amount_input_feild_in_bill_wise_break_up()
        Amount_input_feild_in_bill_wise_break_up1.send_keys(Keys.END)  # Move cursor to the end
        Amount_input_feild_in_bill_wise_break_up1.send_keys(Keys.SHIFT + Keys.HOME)  # Select all text
        Amount_input_feild_in_bill_wise_break_up1.send_keys(Keys.DELETE)

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up_locator = wait.until(
            EC.presence_of_element_located(self.error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up))

        if error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_of_invalid_input_in_Amount_feild_in_bill_wise_break_up_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid input"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Amount feild is not displayed")

    def cr_dr_selection_slab_wise_details_element(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        cr_dr_selection_slab_wise_details_locator = wait.until(
            EC.presence_of_element_located(self.cr_dr_selection_slab_wise_details))
        cr_dr_selection_slab_wise_details_locator.click()
        return cr_dr_selection_slab_wise_details_locator

    def list_of_cr_dr_elements_in_slab_wise_rates(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        list_of_cr_dr_values_in_bill_wise_break_up_locator = wait.until(
            EC.presence_of_all_elements_located(self.list_of_cr_dr_values_in_bill_wise_break_up))
        frd_list = ["Dr", "Cr"]

        for element in list_of_cr_dr_values_in_bill_wise_break_up_locator:
            element_text = element.text
            if any(item in element_text for item in frd_list):
                print(f"elements in 'list_of_cr_dr_values' and 'frd_list' are equal")
            else:
                print(f"elements in 'list_of_cr_dr_values' and 'frd_list' are not equal")
        num_elements = len(list_of_cr_dr_values_in_bill_wise_break_up_locator)
        # Generate a random index within the valid range of the list
        random_index = random.randint(0, num_elements - 1)
        # Click the element at the randomly generated index
        list_of_cr_dr_values_in_bill_wise_break_up_locator[random_index].click()

        return list_of_cr_dr_values_in_bill_wise_break_up_locator

    def Add_button_in_bill_wise_for_new_feild_element(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        Add_button_in_bill_wise_for_new_feild_locator = wait.until(
            EC.presence_of_element_located(self.Add_button_in_bill_wise_for_new_feild))
        Add_button_in_bill_wise_for_new_feild_locator.click()

    def delete_button_in_bill_wise_break_up(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        table_row_element_for_delete_button_locator = wait.until(
            EC.presence_of_element_located(self.delete_button_in_slab_wise_rates))
        actions = ActionChains(self.driver)
        actions.move_to_element(table_row_element_for_delete_button_locator).perform()
        time.sleep(4)
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        delete_button_in_slab_wise_rates_locator = wait.until(
            EC.presence_of_element_located(self.delete_button_in_slab_wise_rates))
        delete_button_in_slab_wise_rates_locator.click()

        self.second_amount_feild_locator = (
            By.XPATH, '//input[@name="ledgerOpeningBalBreakUpInfo[1].amount" and @id="obp41"]')
        self.second_block_cr_dr_drop_down_click = (
            By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[4]')
        self.second_cr_dr_list = (By.XPATH,
                                  '//li[normalize-space(text())="Dr"]//parent::ul[@id="obp51-listbox" and @aria-labelledby="obp51-label"]/li')
        self.matched_text_when_values_are_same = (
            By.XPATH, '//span[normalize-space(text())="Matched With Credit Amount"]')
        self.mismatched_text_when_values_are_not_same = (
            By.XPATH, '//span[normalize-space(text())="Mismatched With Credit Amount"]')
        self.close_button_in_opening_balance = (By.XPATH,
                                                '//div[normalize-space(text())="Opening Balance"]//following-sibling::div/button[@class="p-dialog-header-icon p-dialog-header-close p-link"]')
        self.click_on_attachments_button = (By.XPATH, '//span[normalize-space(text())="Attachments"]')
        self.close_button_in_attachments = (By.XPATH,
                                            '//div[normalize-space(text())="Attachments"]//following-sibling::div/button[@class="p-dialog-header-icon p-dialog-header-close p-link"]')
        self.drag_and_drop_text = (By.XPATH, '//p[normalize-space(text())="Drag & Drop or Choose file to Upload"]')
        self.format_text_in_Attachments = (
            By.XPATH, '//p[normalize-space(text())="Supported Formats PNG, JPG, XLS, PDF Files are allowed"]')
        self.click_attachments_button = (By.XPATH, '//button[@id="Abtn"and text()=" Add Attachments"]')

    # logic for DR
    def bill_wise_break_up_logic_dr(self):
        # OPENING BALANCE INPUT VALUE -- 50
        open_balance_value_input_feild_element1 = self.open_balance_value_input_feild_element()
        value = open_balance_value_input_feild_element1.get_attribute("value")
        # AGAIN CLICKING DROPDOWN
        opening_balance_input_value_unit_value1 = self.opening_balance_input_value_unit_value()
        opening_balance_input_value_unit_value1.click()
        # CLICK FIRST INDEX ELEMENT DR IN LIST -- dr
        list_of_unit_values_elements1 = self.list_of_unit_values_elements()
        list_of_unit_values_elements1[0].click()
        # FIRST AMOUNT VALUE AS ALREDDY FILLED
        open_balance_value_input_feild_element1 = self.open_balance_value_input_feild_element()
        open_balance_value_input_feild_element1.send_keys("100")
        value1 = open_balance_value_input_feild_element1.get_attribute("value")
        # CLICKING CR/DR DROPDOWN
        cr_dr_selection_slab_wise_details_element1 = self.cr_dr_selection_slab_wise_details_element()
        cr_dr_selection_slab_wise_details_element1.click()
        # SELECTING CR FROM THE LIST
        list_of_cr_dr_elements_in_slab_wise_rates1 = self.list_of_cr_dr_elements_in_slab_wise_rates()
        list_of_cr_dr_elements_in_slab_wise_rates1[0].click()
        # SECOND AMOUNT VALUE
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        second_amount_feild_locator_element = wait.until(
            EC.presence_of_element_located(self.second_amount_feild_locator))
        second_amount_feild_locator_element.send_keys("50")
        value2 = second_amount_feild_locator_element.get_attribute("value")
        # SECOND DROP DOWN CR_DR CLICK
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        second_block_cr_dr_drop_down_click_element = wait.until(
            EC.presence_of_element_located(self.second_block_cr_dr_drop_down_click))
        second_block_cr_dr_drop_down_click_element.click()
        # SECOND DROPDOWN CR/DR LIST --CR
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        second_cr_dr_list_elements = wait.until(
            EC.presence_of_all_elements_located(self.second_cr_dr_list))
        second_cr_dr_list_elements[1].click()

        if list_of_unit_values_elements1.text == "Dr":
            if value == "50":
                if list_of_cr_dr_elements_in_slab_wise_rates1.text == "Dr":
                    if value1 == "100":
                        if second_block_cr_dr_drop_down_click_element.text == "Cr":
                            if value2 == "50":
                                if value == value1 + value2:
                                    wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                                                         ignored_exceptions=[TimeoutException])
                                    matched_text_when_values_are_same_text = wait.until(
                                        EC.presence_of_all_elements_located(self.matched_text_when_values_are_same))
                                    text = matched_text_when_values_are_same_text.text
                                    Expected_text = "Matched With Credit Amount"
                                    if text == Expected_text:
                                        print("Both text and expected text are equal")
                                    else:
                                        print("Both text and expected text are not equal")
                            else:
                                print("the value in second Amount feild is not '50'")
                        else:
                            print("the second drop down element is not 'Cr'")
                    else:
                        print("the value in first input feild is not '100'")
                else:
                    print("the first drop down element is not 'Dr'")
            else:
                print("the opening balance text is not 'Dr'")

    def bill_wise_details_logic_for_dr_mismatched_text(self):
        # OPENING BALANCE INPUT VALUE -- 50
        open_balance_value_input_feild_element1 = self.open_balance_value_input_feild_element()
        value = open_balance_value_input_feild_element1.get_attribute("value")
        # AGAIN CLICKING DROPDOWN
        opening_balance_input_value_unit_value1 = self.opening_balance_input_value_unit_value()
        opening_balance_input_value_unit_value1.click()
        # CLICK FIRST INDEX ELEMENT DR IN LIST -- dr
        list_of_unit_values_elements1 = self.list_of_unit_values_elements()
        list_of_unit_values_elements1[0].click()
        # FIRST AMOUNT VALUE AS ALREDDY FILLED
        open_balance_value_input_feild_element1 = self.open_balance_value_input_feild_element()
        open_balance_value_input_feild_element1.send_keys("100")
        value1 = open_balance_value_input_feild_element1.get_attribute("value")
        # CLICKING CR/DR DROPDOWN
        cr_dr_selection_slab_wise_details_element1 = self.cr_dr_selection_slab_wise_details_element()
        cr_dr_selection_slab_wise_details_element1.click()
        # SELECTING CR FROM THE LIST
        list_of_cr_dr_elements_in_slab_wise_rates1 = self.list_of_cr_dr_elements_in_slab_wise_rates()
        list_of_cr_dr_elements_in_slab_wise_rates1[0].click()
        # SECOND AMOUNT VALUE
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        second_amount_feild_locator_element = wait.until(
            EC.presence_of_element_located(self.second_amount_feild_locator))
        second_amount_feild_locator_element.send_keys("100")
        value2 = second_amount_feild_locator_element.get_attribute("value")
        # SECOND DROP DOWN CR_DR CLICK
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        second_block_cr_dr_drop_down_click_element = wait.until(
            EC.presence_of_element_located(self.second_block_cr_dr_drop_down_click))
        second_block_cr_dr_drop_down_click_element.click()
        # SECOND DROPDOWN CR/DR LIST --CR
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        second_cr_dr_list_elements = wait.until(
            EC.presence_of_all_elements_located(self.second_cr_dr_list))
        second_cr_dr_list_elements[1].click()

        if list_of_unit_values_elements1.text == "Dr":
            if value == "50":
                if list_of_cr_dr_elements_in_slab_wise_rates1.text == "Dr":
                    if value1 == "100":
                        if second_block_cr_dr_drop_down_click_element.text == "Cr":
                            if value2 == "50":
                                if value == value1 + value2:
                                    wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                                                         ignored_exceptions=[TimeoutException])
                                    mismatched_text_when_values_are_not_same_text = wait.until(
                                        EC.presence_of_all_elements_located(
                                            self.mismatched_text_when_values_are_not_same))
                                    text = mismatched_text_when_values_are_not_same_text.text
                                    Expected_text = "Mismatched With Credit Amount"
                                    if text == Expected_text:
                                        print("Both text and expected text are equal")
                                    else:
                                        print("Both text and expected text are not equal")
                            else:
                                print("the value in second Amount feild is not '50'")
                        else:
                            print("the second drop down element is not 'Cr'")
                    else:
                        print("the value in first input feild is not '100'")
                else:
                    print("the first drop down element is not 'Dr'")
            else:
                print("the opening balance text is not 'Dr'")

    def close_button_in_opening_balance_locator(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[TimeoutException])
        close_button_in_opening_balance_element = wait.until(
            EC.element_to_be_clickable(self.close_button_in_opening_balance))
        self.driver.execute_script("arguments[0].click();", close_button_in_opening_balance_element)

    # ATTACHMENTS
    def click_on_attachments(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[TimeoutException])
        click_on_attachments_button_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_attachments_button))
        self.driver.execute_script("arguments[0].click();", click_on_attachments_button_locator)
        return click_on_attachments_button_locator

    def close_and_reopen_with_alt_3(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[TimeoutException])
        close_button_in_attachments_locator = wait.until(
            EC.element_to_be_clickable(self.close_button_in_attachments))
        close_button_in_attachments_locator.click()
        # CHECK FOR ESCAPE CLOSING
        click_on_attachments1 = self.click_on_attachments()
        click_on_attachments1.click()
        # CLICK ESC FOR CLOSING
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        # OPEN WITH ALT+4
        actions = ActionChains(self.driver)
        actions.key_down(Keys.ALT).send_keys('4').key_up(Keys.ALT).perform()

    def attachments_text_locator(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[TimeoutException])
        drag_and_drop_text_element = wait.until(
            EC.element_to_be_clickable(self.drag_and_drop_text))
        Expected_text = "Drag & Drop or Choose file to Upload"
        text = drag_and_drop_text_element.text
        if Expected_text == text:
            print("Expected text and text are for drag and drop are equal")
        else:
            print("Expected text and text are for drag and drop are not equal")
        # SUPPORTED FORMAT TEXT
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[TimeoutException])
        format_text_in_Attachments_locator = wait.until(
            EC.element_to_be_clickable(self.format_text_in_Attachments))
        text1 = format_text_in_Attachments_locator.text
        if Expected_text == text:
            print("Expected text and text of formats in attachments are equal")
        else:
            print("Expected text and text of formats in attachments are not equal")

    def click_attachments_button(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[TimeoutException])
        click_attachments_button_element = wait.until(
            EC.element_to_be_clickable(self.click_attachments_button))
        click_attachments_button_element.click()
