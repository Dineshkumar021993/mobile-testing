import time
import sys
from selenium.common import ElementNotVisibleException, NoSuchElementException, TimeoutException, \
    StaleElementReferenceException
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC

from tests.conftest import *
from selenium.webdriver.common.action_chains import ActionChains


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_locator = (By.ID, "emailOrPhoneNum")
        self.nextbutton_locator = (By.XPATH, "//button[@data-testid= 'sign-in-verify']")
        self.password_locator = (By.XPATH, "//input[@data-testid='password-input']")
        self.login_button_locator = (By.XPATH, "//button[@type='submit']")

    def enter_username(self, username):
        self.driver.find_element(*self.username_locator).send_keys(username)

    def click_NextButton(self):
        self.driver.find_element(*self.nextbutton_locator).click()

    def enter_password(self, password):
        self.driver.find_element(*self.password_locator).send_keys(password)

    def click_login_button(self):
        self.driver.find_element(*self.login_button_locator).click()


class CreateGroup:
    def __init__(self, driver):
        self.driver = driver
        self.create_button_locator = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_on_masters = (By.XPATH,
                                 '//button[@id="MODULE0" or @class = "btn btn-light btn-lg font-size-14 text-dark text-start border-radius-5px b-l-highlight"]')
        self.click_on_groups = (By.ID, 'SUB_MODULE1')
        self.check_mandatory_star = (By.XPATH, '(//div[@class="p-rel"])[1]')
        self.enter_Group_name = (By.NAME, 'name')
        self.validation_message = (By.XPATH, '//i[@class= "fi fi-br-info font-size-14"]')
        self.enter_text_in_undergroup = (By.XPATH,
                                         '//div[@class="MuiInputBase-root MuiOutlinedInput-root MuiInputBase-colorPrimary MuiInputBase-fullWidth MuiInputBase-formControl MuiInputBase-sizeSmall MuiInputBase-adornedEnd MuiAutocomplete-inputRoot css-segi59"]')
        self.click_loans_Advances = (By.XPATH, '//li[normalize-space(text()) = "Loans & Advances (Asset)"]')
        # self.print_elements_in_dropdown = (By.XPATH, '//ul[@id="G2-listbox"]//li')
        self.click_on_statutory = (By.XPATH, "//li[normalize-space(text())='Statutory']")
        self.GST_element_in_statutory = (By.XPATH, '//div[@class="col-12 btn-list-type-ul last-hr-rem"]//button')
        self.sign_in_page_Toast_message = (
            By.XPATH, '//div[normalize-space(text())="Welcome back! You have successfully signed in."]')
        self.primary_group_under_group_dropdown = (By.XPATH, '//li[normalize-space(text())="Primary"]')
        self.nature_of_group_dropdown = (By.ID, 'G3-listbox')
        self.click_on_libialities_in_nature_of_group = (By.ID, 'G3-option-3')
        self.enable_configurations_for_alias_name_schedule3 = (By.XPATH, '//span[normalize-space(text())="Alt+2"]')
        self.click_on_alias_schedule_inside_popup = (By.XPATH, '//div[@class="p-checkbox-box"]')
        self.close_window_popup_in_configuration_tab = (By.XPATH, '//i[@class="fa fa-times c-pointer"]')
        self.click_on_select_organisation_drop_down = (
            By.XPATH, '(//span[@class="p-dropdown-trigger-icon p-clickable pi pi-chevron-down"])[1]')
        self.select_new_org_data_in_dropdown = (By.XPATH, '(//div[normalize-space(text())="new org with all data"])[1]')
        self.click_Gst_toggle_button_in_statutory_in_group_creation = (
            By.XPATH, '//span[@class="p-inputswitch-slider"]')
        self.click_select_on_Gst_group = (By.XPATH, '(//div[@class="p-radiobutton-box"])[2]')
        self.click_on_Gst_dropdown = (By.ID, "StatutoryGstInput0")
        self.select_all_drop_down_elements = (
            By.XPATH, '//ul[@class="MuiAutocomplete-listbox autocomplete-listbox css-ue1yok"]//li')
        self.click_on_HGF = (By.XPATH, '//li[normalize-space(text())="HGF"]')
        self.check_mandatory_star_in_Applicablefrom = (By.XPATH, '(//div[@class="p-rel select-inp"])[1]')
        self.check_default_date_in_Applicable_from = (By.ID, "StatutoryGstInput2")
        self.check_hsn_input = (By.ID, 'StatutoryGstInput5')
        self.check_description_input = (By.ID, "StatutoryGstInput6")
        self.check_transcation_type_placeholder_locator = (By.XPATH, '(//span[@class="p-input-icon-rem w-100"])[11]')
        self.click_transcation_type_dropdown = (By.XPATH,
                                                '(//div[@class="MuiFormControl-root MuiFormControl-fullWidth MuiTextField-root form-control p-rel auto-width-input css-feqhe6"])[5]')
        self.check_transcation_type_dropdown_elements = (By.XPATH, '//ul[@id="StatutoryGstInput8-listbox"]//li')
        self.click_reverse_charge_applicability_drop_down = (By.XPATH,
                                                             '(//button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[3]')
        self.get_reverse_charge_capability_dropdown_list = (By.XPATH, '//ul[@id="StatutoryGstInput7-listbox"]//li')
        self.check_mandatory_star_in_Taxabity_drop_down = (By.XPATH, '(//div[@class="p-rel select-inp"])[8]')
        self.check_placeholder_availability = (By.ID, "StatutoryGstInput10")
        self.check_validation_error_message = (By.XPATH, '(//i[@aria-label="This field is required"])[2]')

    def print_toast_message(self):
        toast = self.driver.find_element(*self.sign_in_page_Toast_message)
        actual_message = toast.text
        expected_message = "Welcome back! You have successfully signed in."
        if expected_message == actual_message:
            print("Toast message validation successfully")
        else:
            print(f"expected_message:'{expected_message}',but got:'{actual_message}'")

    def select_organisation_in_drop_down(self):
        self.driver.find_element(*self.click_on_select_organisation_drop_down).click()

    def click_on_new_org_data_dropdown(self):
        self.driver.find_element(*self.select_new_org_data_in_dropdown).click()

    def click_on_create_button(self):
        self.driver.find_element(*self.create_button_locator).click()

    def Click_on_masters(self):
        self.driver.find_element(*self.click_on_masters).click()

    def Click_on_groups(self):
        self.driver.find_element(*self.click_on_groups).click()

    def Check_mandatory_star(self):
        mandatory_star = self.driver.find_element(*self.check_mandatory_star)
        mandatory_star_text = mandatory_star.text
        if '*' in mandatory_star_text:
            print("mandatory star is present")
        else:
            print("mandatory star is not present")
        sys.stdout.flush()

    def check_place_holder_is_there_or_not(self):
        attribute_value = self.driver.find_element(*self.enter_Group_name)
        placeholder_value = attribute_value.get_attribute("placeholder")

        if placeholder_value is not None:
            print(f"Placeholder attribute is present with value: {placeholder_value}")
        else:
            print("Placeholder attribute is not present")

    def check_validation_text(self, emptyvalue, expected_validation_message):
        check_validation_for_group_name_feild = self.driver.find_element(*self.enter_Group_name)
        check_validation_for_group_name_feild.click()
        check_validation_for_group_name_feild.send_keys(emptyvalue + Keys.ENTER)
        time.sleep(3)
        validation_message_text = self.driver.find_element(*self.validation_message)
        if validation_message_text.is_displayed():
            actual_validation_message = validation_message_text.text
            print(f'Success: Validation message "{actual_validation_message}" is displayed.')
            print(f'Success: Validation message "{validation_message_text}" is displayed.')
            if actual_validation_message == expected_validation_message:
                print("Actual and expected validation messages match.")
            else:
                print("Error: Actual and expected validation messages do not match.")
        else:
            print("Error: Validation message is not displayed")

    def check_alpha_numeric_special_characters(self, text):
        input_text = self.driver.find_element(*self.enter_Group_name)
        input_text.send_keys(text)

    # def enter_group_name_details(self, groupname):
    #     self.driver.find_element(*self.enter_Group_name).send_keys(groupname)

    # def enter_text_in_under_group_feild(self):
    #     dropdown = self.driver.find_element(*self.enter_text_in_undergroup)
    #     dropdown.click()
    #     time.sleep(3)
    #     elements_in_dropdown = self.driver.find_elements(*self.print_elements_in_dropdown)
    #     print(len(elements_in_dropdown))
    #     for element in elements_in_dropdown:
    #         print(element.text)
    #         time.sleep(2)

    # def check_validations_in_statutory_regarding_to_under_group_selection(self):
    #     # Click on the dropdown
    #     dropdown = self.driver.find_element(*self.enter_text_in_undergroup)
    #     dropdown.click()

    # # Select "Provisions" from the dropdown
    # provision_element = self.driver.find_element(*self.click_provision_element)
    # provision_element.click()
    #
    # # Wait for the dropdown to contain "Provisions"
    # WebDriverWait(self.driver, 10).until(
    #     EC.text_to_be_present_in_element_value(self.enter_text_in_undergroup, "Provisions"))
    #
    # # Click on the statutory element
    # click_statutory = self.driver.find_element(*self.click_on_statutory)
    # click_statutory.click()
    #
    # # Switch to the new window
    # enter_to_dropdown_to_check_gst_details = self.driver.window_handles[-1]
    # self.driver.switch_to.window(enter_to_dropdown_to_check_gst_details)

    # # Find all GST elements in the statutory page
    # all_elements = WebDriverWait(self.driver, 10).until(
    #     EC.presence_of_all_elements_located(self.GST_element_in_statutory))
    #
    # # Variable to track the success of the click
    # clicked_successfully = False
    #
    # # Iterate through elements and click the first enabled element
    # for element in all_elements:
    #     if element.is_enabled():
    #         element.click()
    #         clicked_successfully = True
    #         break
    #
    # if clicked_successfully:
    #     print("Element clicked successfully")
    # else:
    #     print("Element not clicked successfully")

    def click_on_primary_details(self):
        dropdown = self.driver.find_element(*self.enter_text_in_undergroup)
        dropdown.click()
        click_on_primary = self.driver.find_element(*self.primary_group_under_group_dropdown)
        click_on_primary.click()
        time.sleep(2)

        nature_of_group_dropdown = self.driver.find_element(*self.nature_of_group_dropdown)
        if dropdown.text == "Primary":
            if nature_of_group_dropdown.is_displayed() and nature_of_group_dropdown.is_enabled():
                default_option = nature_of_group_dropdown.first_selected_option
                default_option1 = default_option.text
                if default_option1 == "Assests":
                    print("Nature of Group dropdown is defaulty opening")
                    action_chains = ActionChains(browser())
                    action_chains.move_to_element(nature_of_group_dropdown).click().send_keys(
                        Keys.ARROW_DOWN).perform()
                    for option in default_option1:
                        print(option.text)
        click_on_liabilities = self.driver.find_element(*self.click_on_libialities_in_nature_of_group)
        click_on_liabilities.click()

    def check_validations_in_statutory_regarding_to_under_group_selection(self):
        # Click on the dropdown
        dropdown = self.driver.find_element(*self.enter_text_in_undergroup)
        dropdown.click()

        # Select "Provisions" from the dropdown
        provision_element = self.driver.find_element(*self.click_loans_Advances)
        provision_element.click()

        # Wait for the dropdown to contain "Provisions"
        # WebDriverWait(self.driver, 10).until(
        #     EC.text_to_be_present_in_element_value(self.enter_text_in_undergroup, "Provisions"))

        # Click on the statutory element
        click_statutory = self.driver.find_element(*self.click_on_statutory)
        click_statutory.click()

        # Switch to the new window
        enter_to_dropdown_to_check_gst_details = self.driver.window_handles[-1]
        self.driver.switch_to.window(enter_to_dropdown_to_check_gst_details)

        # Find all GST elements in the statutory page
        all_elements = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(self.GST_element_in_statutory))

        # Variable to track the success of the click
        clicked_successfully = False

        # Iterate through elements and click the first enabled element
        for element in all_elements:
            if element.is_enabled():
                element.click()
                clicked_successfully = True
                break

        if clicked_successfully:
            print("Element clicked successfully")
        else:
            print("Element not clicked successfully")

        # click_on_configuration_for_alias_schedule3 = self.driver.find_element(
        #     *self.enable_configurations_for_alias_name_schedule3)
        # click_on_configuration_for_alias_schedule3.click()
        # time.sleep(1)
        # enter_to_dropdown_to_enable_alias_schedule3 = self.driver.window_handles[-1]
        # self.driver.switch_to.window(enter_to_dropdown_to_enable_alias_schedule3)
        # time.sleep(5)
        # click_elements = self.driver.find_elements(*self.click_on_alias_schedule_inside_popup)
        # for elements in click_elements:
        #     elements.click()
        #     time.sleep(3)
        # time.sleep(2)
        # close_configurations_tab = self.driver.find_element(*self.close_window_popup_in_configuration_tab)
        # close_configurations_tab.click()

    def click_on_Gst_toggle_in_statutory(self):
        click_on_toggle = self.driver.find_element(*self.click_Gst_toggle_button_in_statutory_in_group_creation)
        click_on_toggle.click()

        click_on_radio_button = self.driver.find_element(*self.click_select_on_Gst_group)
        click_on_radio_button.click()
        time.sleep(3)

        check_placeholder_is_present_select_Gst_dropdown = self.driver.find_element(*self.click_on_Gst_dropdown)
        placeholder_value = check_placeholder_is_present_select_Gst_dropdown.get_attribute("placeholder")
        if placeholder_value is not None:
            print(f"Placeholder attribute is present with value: {placeholder_value}")
        else:
            print("Placeholder attribute is not present")

        # click_on_select_on_gst = self.driver.find_element(*self.click_on_Gst_dropdown)
        check_placeholder_is_present_select_Gst_dropdown.click()
        time.sleep(3)

        click_on_select_drop_down = self.driver.find_elements(*self.select_all_drop_down_elements)
        print(len(click_on_select_drop_down))
        for element in click_on_select_drop_down:
            print(element.text)
            time.sleep(1)
        time.sleep(3)

        click_on_HGF = self.driver.find_element(*self.click_on_HGF)
        click_on_HGF.click()
        time.sleep(3)

        check_mandatory_star = self.driver.find_element(*self.check_mandatory_star_in_Applicablefrom)
        check_mandatory_star1 = check_mandatory_star.text
        if '*' in check_mandatory_star1:
            print('mandatory star is present')
        else:
            print('mandatory star is not present')
        time.sleep(3)

        check_default_date = self.driver.find_element(*self.check_default_date_in_Applicable_from)
        check_default_date.click()
        check_default_date1 = check_default_date.text
        if check_default_date1 == "01/04/2022":
            print("default date available")
        else:
            print("default date not available")

        time.sleep(5)

        check_HSN_details_is_default = self.driver.find_element(*self.check_hsn_input)
        default_value = check_HSN_details_is_default.get_attribute("value")
        if default_value:
            print(f"The input field has the default text: '{default_value}'.")
        else:
            print("No default text found in the input field.")

        time.sleep(5)

        Check_description_element = self.driver.find_element(*self.check_description_input)
        sample_input = "A1!@#$%^&*()_+-={}[]|;:',.<>?/" + "B" * 180
        Check_description_element.clear()
        Check_description_element.send_keys(sample_input)
        entered_value = Check_description_element.get_attribute("value")
        print(f"Entered value: {entered_value}")

        time.sleep(5)

        check_transcation_type_place_holder = self.driver.find_element(*self.check_transcation_type_placeholder_locator)
        check_transcation_type_place_holder1 = check_transcation_type_place_holder.text
        if '*' in check_transcation_type_place_holder1:
            print("mandatory star is present")
        else:
            print("mandatory star is not present")
        time.sleep(5)

        # Click_transcation_type_dropdown = self.driver.find_element(*self.click_transcation_type_dropdown)
        # Click_transcation_type_dropdown.click()
        # time.sleep(3)
        #
        # try:
        #     friend_list = [
        #         "Not Applicable", "Branch Transfer Inward", "Branch Transfer Outward", "Deemed Exports Exempt",
        #         "Deemed Exports Nil Rated", "Deemed Exports Taxable",
        #         "Export Exempted", "Export LUT/Bond", "Export Nil Rated", "Export Taxable", "Import Exempt",
        #         "Imports Nil Rated", "Imports Taxable", "Interstate purchase Exempt",
        #         "Interstate purchase From Unregistered Dealer-Exempted",
        #         "Interstate purchase From Unregistered Dealer-Nil Rated",
        #         "Interstate purchase From Unregistered Dealer-service",
        #         "Interstate purchase From unregistered Dealer-Taxable",
        #         "Interstate purchase Nil Rated",
        #         "Interstate purchase Taxable",
        #         "Interstate sale Exempt",
        #         "Interstate sales Nil Rated",
        #         "Interstate sales Taxable",
        #         "Interstate sales to Embassy/UN Body Exempt",
        #         "Interstate sales to Embassy /UN Body Nil Rated",
        #         "Interstate sales to Embassy/UN Body Taxable",
        #         "Intrastate Deemed Exports Exempt",
        #         "Intrastate Deemed Exports Nil Rated",
        #         "Intrastate Deemed Export Taxable",
        #         "Intrastate purchase Deemed Export -Exempted",
        #         "Intrastate purchase Deemed Export -Nil Rated",
        #         "Intrastate purchase Deemed Export- Taxable",
        #         "Purchase Deemed Export -Exempted",
        #         "Purchase Deemed Export -Nil Rated",
        #         "Purchase Deemed Exports- Taxable",
        #         "Purchase Exempt",
        #         "Purchase From composition Dealer",
        #         "Purchase From SEZ- Exempt",
        #         "Purchase From SEZ-LUT/Bond",
        #         "purchase From SEZ -Nil Rated",
        #         "purchase From SEZ- Taxable",
        #         "Purchase From SEZ (Without Bill Of Entry)-Exempt",
        #         "Purchase From SEZ(Without Bill Of Entry)-Nil Rated",
        #         "Purchase From SEZ(Without Bill Of Entry)-Taxable",
        #         "Purchase From Unregistered Dealer-Exempted",
        #         "Purchase From Unregistered Dealer-Nil Rated",
        #         "Purchase From Unregistered Dealer-Taxable",
        #         "Purchase Nil Rated",
        #         "Purchase Taxable",
        #         "Sales Exempt",
        #         "Sales Nil Rated",
        #         "Sales Taxable",
        #         "Sales to consumer-Exempt",
        #         "Sales to consumer-Nil Rated",
        #         "Sales to consumer-Taxable",
        #         "Sales to SEZ- Exempt",
        #         "Sales to SEZ-LUT/Bond",
        #         "Sales to SEZ - Nil Rated",
        #         "Sales to SEZ- Taxable"
        #     ]
        #
        #     get_all_transcation_type_dropdown_elements = self.driver.find_elements(
        #         *self.check_transcation_type_dropdown_elements)
        #     print(len(get_all_transcation_type_dropdown_elements))
        #     for element1 in get_all_transcation_type_dropdown_elements:
        #         element_text = element1.text.strip()
        #         if element_text in friend_list:
        #             print(f"Found match: {element_text}")
        #         else:
        #             print(f"No match for: {element_text}")
        #         time.sleep(3)
        #
        #
        # except (StaleElementReferenceException, TimeoutException):
        #     pass
        #     time.sleep(3)

        check_reverse_charge_dropdown_default_value = self.driver.find_element(
            *self.click_reverse_charge_applicability_drop_down)

        if check_reverse_charge_dropdown_default_value.is_selected == "not applicable":
            print("not applicable is selected as default")
        else:
            print("applicable is selected as default")
        time.sleep(5)

        click_reverse_charge_applicable_dropdown = self.driver.find_element(
            *self.click_reverse_charge_applicability_drop_down)
        click_reverse_charge_applicable_dropdown.click()

        try:
            friend_list1 = ["Applicable", "Not Applicable"]

            click_dropdown_reverse_charge_list = self.driver.find_elements(
                *self.get_reverse_charge_capability_dropdown_list)
            print(len(click_dropdown_reverse_charge_list))

            for element2 in click_dropdown_reverse_charge_list:
                element2_text = element2.text
                if element2_text in friend_list1:
                    print(f"Found match: {element2_text}")
                else:
                    print(f"No match for: {element2_text}")
                time.sleep(2)

        except (StaleElementReferenceException, TimeoutException):
            pass

        # taxability drop down

        Check_taxability_drop_down_mandatory_star = self.driver.find_element(
            *self.check_mandatory_star_in_Taxabity_drop_down).text
        if '*' in Check_taxability_drop_down_mandatory_star:
            print("mandatory star is print")
        else:
            print("mandatory star is not present")

        time.sleep(3)

        check_placeholder_in_taxability = self.driver.find_element(*self.check_placeholder_availability)
        check_placeholder_in_taxability1 = check_placeholder_in_taxability.get_attribute("placeholder")
        if check_placeholder_in_taxability1 is not None:
            print(f"print placeholder value is:{check_placeholder_in_taxability1}")
        else:
            print("placeholder is not available")
        time.sleep(3)

        check_placeholder_in_taxability_default_value = self.driver.find_element(*self.check_placeholder_availability)
        check_placeholder_in_taxability1 = check_placeholder_in_taxability.get_attribute("value")
        if check_placeholder_in_taxability1 == "Taxable":
            print(f"default value in dropdown is:{check_placeholder_in_taxability_default_value}")
        else:
            print("default value is not taxable")

        time.sleep(3)

        check_error_message = self.driver.find_element(*self.check_placeholder_availability)

        # Send keys to the element (assuming it's an input field) and press Enter
        check_error_message.send_keys(" ")
        check_error_message.send_keys(Keys.ENTER)

        # Wait for the validation error message to be visible
        wait = WebDriverWait(self.driver, 10)
        click_validation_message = wait.until(EC.visibility_of_element_located(self.check_validation_error_message))

        # Perform a mouse hover action on the validation error message
        ActionChains(self.driver).move_to_element(click_validation_message).perform()

        # Retrieve and print the error message text
        error_message_main_text = click_validation_message.text
        if error_message_main_text == "This field is required":  # Corrected the spelling
            print(f"The tooltip: {error_message_main_text}")
        else:
            print("Error message not displayed")
