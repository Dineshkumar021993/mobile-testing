from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common import NoSuchElementException, TimeoutException, StaleElementReferenceException, \
    ElementClickInterceptedException, ElementNotInteractableException
from selenium.webdriver.support import expected_conditions as EC
import time
from datetime import datetime


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_locator = (By.ID, "emailOrPhoneNum")
        self.nextbutton_locator = (By.XPATH, "//button[@data-testid= 'sign-in-verify']")
        self.password_locator = (By.XPATH, "//input[@data-testid='password-input']")
        self.login_button_locator = (By.XPATH, "//button[@type='submit']")

    def enter_username(self, username):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_CreateButton_On_MainPage = wait.until(
            EC.presence_of_element_located(self.username_locator))
        Click_CreateButton_On_MainPage.send_keys(username)

    def click_NextButton(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_CreateButton_On_MainPage = wait.until(
            EC.presence_of_element_located(self.nextbutton_locator))
        Click_CreateButton_On_MainPage.click()

    def enter_password(self, password):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException,
                                                 TimeoutException])
        Click_CreateButton_On_MainPage = wait.until(
            EC.presence_of_element_located(self.password_locator))
        Click_CreateButton_On_MainPage.send_keys(password)

    def click_login_button(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_CreateButton_On_MainPage = wait.until(
            EC.presence_of_element_located(self.login_button_locator))
        Click_CreateButton_On_MainPage.click()


class Gst_rate_configuration:
    def __init__(self, driver):

        (self.dropdown1_ID,
         self.check_ineligible_for_input_credit_element,
         self.check_enter_correct_date_but_check_prior_to_books_beginning_from_in_applicable_to,
         self.check_error_message_in_applicable_to_in_revise_rate,
         self.check_enter_correct_date_but_check_prior_to_books_beginning_from,
         self.sgst_in_taxation_in_slab_rates,
         self.cgst_in_taxation_in_slab_rates,
         self.igst_in_taxation_slab_rates,
         self.slab_rates_in_drop_down_click_yes,
         self.slab_rates_taxability_click_No,
         self.check_taxability_in_drop_down,
         self.check_list_in_taxability_drop_down,
         self.check_igst_check_box,
         self.after_click_text,
         self.text,
         self.click_taxability_drop_down_in_slab_rates,
         self.check_taxability_dropdown_in_slab_rate,
         self.check_end_unit_price,
         self.start_unit_price,
         self.check_consider_check_box,
         self.check_table_based_on_slab_rates_feild,
         self.click_on_slab_rates_feild,
         self.check_cess_input_feild_placeholder,
         self.cgst_input_feild,
         self.sgst_input_feild,
         self.check_applicable_to_locator,
         self.click_on_revise_category,
         self.check_error_message_in_applicable_from_in_revise_rate,
         self.IGST_placeholder_and_default_value,
         self.check_ineligible_for_input_credit_locator, self.click_taxable_from_list,
         self.Reverse_charge_Applicability,
         self.check_name_text,
         self.Taxability_drop_down_link,
         self.Taxability_dropdown,
         self.name_feild_in_create_category, self.click_on_create_category, self.click_on_search_button,
         self.Gst_rate_configuration_list,
         self.click_on_statutory, self.click_on_New_button_in_create_button,
         self.click_on_gst_rate_config_button, self.search_box_checking,
         self.check_error_messsage_in_description_feild,
         self.check_description_input_feild,
         self.check_application_date, self.error_message_in_HSN_code_for_less_than_3no, self.HSN_SAC_input_box,
         self.click_on_taxability_dropdown,
         self.get_drop_down_list, self.Transcation_Type_dropdown_list, self.Transcation_Type_dropdown,
         self.click_on_sub_transcation_dropdown, self.check_on_sub_transcation_type_dropdown_list,
         self.select_exempt_element_in_Taxability_dropdown, self.purchases_element_in_transcation_type_drop_down,
         self.check_calculation_type_on_value_button, self.check_IGST_text, self.check_values_for_on_value_list) = [
                                                                                                                       None] * 59

        self.driver = driver
        self.sign_in_page_Toast_message = (
            By.XPATH, '//div[normalize-space(text())="Welcome back! You have successfully signed in."]')
        self.click_on_select_organisation_drop_down = (
            By.XPATH, '(//span[@class="p-dropdown-trigger-icon p-clickable pi pi-chevron-down"])[1]')
        self.select_mahaveer_beauties_data_dropdown = (
            By.XPATH, '(//div[normalize-space(text())="Lotus Wireless Technologies India Pvt. Ltd -T1st1"])[2]')
        self.click_on_create_button = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')

    def print_toast_message_after_sign_in(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        Toast_message = wait.until(
            EC.presence_of_element_located(self.sign_in_page_Toast_message))
        # Toast_message1 = Toast_message.is_displayed()
        if Toast_message.is_displayed():
            Toast_message1 = Toast_message.text
            if Toast_message1 == "Welcome back! You have successfully signed in.":
                print("Toast message successfully signed in")
            else:
                print("Toast message is not successfully captured")
        else:
            print("Toast message is not displayed")

    def click_on_main_drop_down(self):
        try:
            wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
            click_dropdown_in_main_page = wait.until(
                EC.presence_of_element_located(self.click_on_select_organisation_drop_down))
            click_dropdown_in_main_page.click()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            pass

        time.sleep(5)

    def Select_new_org_drop_down(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[StaleElementReferenceException, TimeoutException,
                                                 NoSuchElementException, ElementClickInterceptedException])
        select_Mahaveer_beauties_in_dropdown = wait.until(
            EC.presence_of_element_located(self.select_mahaveer_beauties_data_dropdown))
        time.sleep(5)
        select_Mahaveer_beauties_in_dropdown.click()

    def Click_on_create_button(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])
        click_on_create_button_element = wait.until(
            EC.presence_of_element_located(self.click_on_create_button))
        click_on_create_button_element.click()

        self.click_on_New_button_in_create_button = (By.XPATH, '//button[normalize-space(text())="New"]')
        self.click_on_statutory = (By.ID, "MODULE4")
        self.click_on_gst_rate_config_button = (By.ID, 'SUB_MODULE4')
        self.search_box_checking = (By.XPATH,
                                    '//input[@class="p-inputtext p-component form-control h-40px shadow-none filter-search-inp figma-bg"]')
        self.Gst_rate_configuration_list = (By.XPATH, '//tbody[@class="p-datatable-tbody"]/tr/td')
        # self.click_on_search_button = (By.XPATH, '//i[@class="pi pi-search"]')

    def Click_on_new_button_in_create_button_element(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])
        Click_on_new_button_in_create_button_locator = wait.until(
            EC.presence_of_element_located(self.click_on_New_button_in_create_button))
        Click_on_new_button_in_create_button_locator.click()

    def Click_on_statutory(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3,
                             ignored_exceptions=[Exception])
        Click_on_statutory_locator = wait.until(
            EC.presence_of_element_located(self.click_on_statutory))
        Click_on_statutory_locator.click()

    def click_on_gst_rate_configuration_button(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])
        Click_on_gst_rate_configuration_locator = wait.until(
            EC.presence_of_element_located(self.click_on_gst_rate_config_button))
        Click_on_gst_rate_configuration_locator.click()

    def search_button_in_Gst_rate_configuration(self):

        try:
            wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                                 ignored_exceptions=[Exception])
            search_box_testing = wait.until(
                EC.presence_of_element_located(self.search_box_checking))
            time.sleep(3)
            # self.driver.refresh()
            # wait = WebDriverWait(self.driver, 10)
            # wait.until(lambda driver: self.driver.execute_script('return document.readyState') == 'complete')
            time.sleep(5)
            data = search_box_testing.send_keys("09012190-GST PURCHASE")
            time.sleep(5)
            print(data)

            # Extract and display the results
            results = wait.until(EC.presence_of_all_elements_located(self.Gst_rate_configuration_list))
            print(len(results))

            for element in results:
                if element == data:
                    print(f"the element is found in list,{data}")
                    break
                else:
                    print("element not found")
                    break
        except (Exception, StaleElementReferenceException):
            pass

        # result_list = [result.text for result in results]
        # if result_list:
        #     print("Search results for '{}':".format(search_box_testing))
        #     for i, result in enumerate(result_list, 1):
        #         print(f"{i}. {result}")
        # else:
        #     print("No results found for '{}'. Try a different search.".format(search_box_testing))

        self.click_on_revise_category = (By.XPATH, '(//button[@class="btn btn-link text-primary p-rel"])[1]')

        self.text = (By.XPATH, '//button[normalize-space(text()) = "09012190-GST PURCHASE"]')
        self.after_click_text = (By.XPATH, '//span[normalize-space(text()) = "09012190-GST PURCHASE"]')

    def Click_on_revise_rate_locator(self):
        try:
            wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                                 ignored_exceptions=[Exception])
            click_on_create_category_element_locator = wait.until(
                EC.presence_of_element_located(self.click_on_revise_category))
            click_on_create_category_element_locator.click()
            time.sleep(5)

            wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                                 ignored_exceptions=[Exception])
            text_element = wait.until(
                EC.presence_of_element_located(self.text))
            text = text_element.text
            print(text)

            wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                                 ignored_exceptions=[Exception])
            after_click_text_locator = wait.until(
                EC.presence_of_element_located(self.after_click_text))
            after_text = after_click_text_locator.text

            if after_text == text:
                print("both are equal")
            else:
                print("both are not equal")
        except (StaleElementReferenceException, TimeoutException, ElementClickInterceptedException) as e:
            print(f"Exception as {e}")
            pass

        self.check_application_date = (By.XPATH,
                                       '//input[@name="applicableFrom"]')
        self.check_error_message_in_applicable_from_in_revise_rate = (
            By.XPATH, '//i[@aria-label="Please enter valid date"]')
        self.check_enter_correct_date_but_check_prior_to_books_beginning_from = (
            By.XPATH, '//i[@class="fi fi-br-info font-size-14"]')

    def check_applicable_from_element(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3,
                             ignored_exceptions=[Exception])
        check_applicable_date_from_locator = wait.until(
            EC.presence_of_element_located(self.check_application_date))
        # wrongdate
        check_applicable_date_from_locator.send_keys("10/23/1992")

        check_applicable_date_from_locator.send_keys(Keys.ENTER)
        time.sleep(5)

        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_for_wrong_date_applicablefrom_feild = wait.until(
            EC.presence_of_element_located(self.check_error_message_in_applicable_from_in_revise_rate))

        if error_message_for_wrong_date_applicablefrom_feild.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_for_wrong_date_applicablefrom_feild).perform()
            # Capture the text of the error message
            error_message_text = error_message_for_wrong_date_applicablefrom_feild.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Please enter valid date"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Transcation Type is not displayed")
        print(check_applicable_date_from_locator)
        check_applicable_date_from_locator.send_keys(Keys.CONTROL + "a")
        time.sleep(4)
        check_applicable_date_from_locator.send_keys(Keys.DELETE)

        check_applicable_date_from_locator.send_keys("10/12/1992")
        check_applicable_date_from_locator.send_keys(Keys.ENTER)

        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        check_enter_correct_date_but_check_prior_to_books_beginning_from_locator = wait.until(
            EC.presence_of_element_located(self.check_enter_correct_date_but_check_prior_to_books_beginning_from))

        if check_enter_correct_date_but_check_prior_to_books_beginning_from_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                check_enter_correct_date_but_check_prior_to_books_beginning_from_locator).perform()
            # Capture the text of the error message
            error_message_text = check_enter_correct_date_but_check_prior_to_books_beginning_from_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Date should not be prior to books beginning date"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Transcation Type is not displayed")

        attribute = datetime.strptime(check_applicable_date_from_locator.get_attribute("value"), "%d/%m/%Y")
        return attribute

    def check_applicable_to(self):
        self.check_applicable_to_locator = (By.XPATH,
                                            '//input[@name="applicableTo"]')
        self.check_error_message_in_applicable_to_in_revise_rate = (
            By.XPATH,
            '//div[@class="p-rel"]//input[@name="applicableTo"]//following-sibling::div//child::i[@aria-label="Please enter valid date"]')
        self.check_enter_correct_date_but_check_prior_to_books_beginning_from_in_applicable_to = (
            By.XPATH,
            '//div[@class="p-rel"]//input[@name="applicableTo"]//following-sibling::div//child::i[@class="fi fi-br-info font-size-14"]')

        wait = WebDriverWait(self.driver, 20, poll_frequency=3,
                             ignored_exceptions=[Exception])
        check_applicable_date_to = wait.until(
            EC.presence_of_element_located(self.check_applicable_to_locator))
        placeholder = check_applicable_date_to.get_attribute("placeholder")
        Expected_placeholder = "DD/MM/YYYY"
        if placeholder == Expected_placeholder:
            print("Both are equal")
        else:
            print("Both are not equal")
        time.sleep(5)
        # Wrong date
        check_applicable_date_to.send_keys("10/33/3000")
        check_applicable_date_to.send_keys(Keys.ENTER)
        try:
            wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
            error_message_for_wrong_date_applicable_to_feild = wait.until(
                EC.presence_of_element_located(self.check_error_message_in_applicable_to_in_revise_rate))

            if error_message_for_wrong_date_applicable_to_feild.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(error_message_for_wrong_date_applicable_to_feild).perform()
                # Capture the text of the error message
                error_message_text = error_message_for_wrong_date_applicable_to_feild.get_attribute("aria-label")
                # Expected error message
                expected_error_message = "please enter valid date"  # Replace with your expected error message
                if error_message_text == expected_error_message:
                    print("Validation error message matches the expected error message:", error_message_text)
                else:
                    print("Validation error message does not match the expected error message. Actual:",
                          error_message_text)
            else:
                print("validation message in Transcation Type is not displayed")


            time.sleep(5)
            check_applicable_date_to.send_keys("10/12/1992")
            wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
            error_message_for_prior_applicable_to_feild = wait.until(
                EC.presence_of_element_located(
                    self.check_enter_correct_date_but_check_prior_to_books_beginning_from_in_applicable_to))

            if error_message_for_prior_applicable_to_feild.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(error_message_for_prior_applicable_to_feild).perform()
                # Capture the text of the error message
                error_message_text = error_message_for_prior_applicable_to_feild.get_attribute("aria-label")
                # Expected error message
                expected_error_message = "Date should not be prior to books beginning date"  # Replace with your expected error message
                if error_message_text == expected_error_message:
                    print("Validation error message matches the expected error message:", error_message_text)
                else:
                    print("Validation error message does not match the expected error message. Actual:",
                          error_message_text)
            else:
                print("validation message in Transcation Type is not displayed")

            attribute_value = check_applicable_date_to.get_attribute("value")
            attribute1 = datetime.strptime(attribute_value, "%d/%m/%Y")
            # object of applicable from function
            check_applicable_from1 = self.check_applicable_from_element()

            if check_applicable_from1 < attribute1:
                print(f"The {check_applicable_from1} is less than {attribute1}")
            else:
                print(f"The {check_applicable_from1} is greater than {attribute1}")
        except (StaleElementReferenceException, TimeoutException, ValueError):
            pass

        self.HSN_SAC_input_box = (By.XPATH,
                                  '//input[@class="form-control  h-40px  f-c-b bg-white" and @placeholder="HSN/SAC Code"and @id= "CGC3"]')
        self.error_message_in_HSN_code_for_less_than_3no = (
            By.XPATH, '//i[@aria-label="Numeric field must be between 4 and 8 digits"]')

    def HSN_SAC_code_input_box_check(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])
        HSN_SAC_code_input_box_check_locator = wait.until(
            EC.presence_of_element_located(self.HSN_SAC_input_box))
        HSN_SAC_code_input_box_check_locator.send_keys("123")
        actions = ActionChains(self.driver)
        actions.move_by_offset(100, 200)
        actions.click().perform()
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_in_HSN_code_for_3no = wait.until(
            EC.presence_of_element_located(self.error_message_in_HSN_code_for_less_than_3no))

        if error_message_in_HSN_code_for_3no.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_in_HSN_code_for_3no).perform()
            # Capture the text of the error message
            error_message_text = error_message_in_HSN_code_for_3no.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Numeric feild must be 4 to 8"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Transcation Type is not displayed")

        HSN_SAC_code_input_box_check_locator.send_keys(Keys.CONTROL + "a")
        HSN_SAC_code_input_box_check_locator.send_keys(Keys.DELETE)
        # HSN code for 8 characters
        HSN_SAC_code_input_box_check_locator.send_keys("123456789")
        attribute = HSN_SAC_code_input_box_check_locator.get_attribute("value")
        length = len(attribute)
        if 4 <= length <= 8:
            print("Allowed: 4 to 8 characters")
        else:
            print("Not allowed: More than 8 characters")

        self.check_description_input_feild = (
            By.XPATH, '//textarea[@class="form-control form-control f-c-b"   and @name="description"]')
        self.check_error_messsage_in_description_feild = (By.XPATH, '//i[@aria-label="Maximun 200 characters allowed"]')

    def check_description_input_feild_locator(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])
        check_description_input = wait.until(
            EC.presence_of_element_located(self.check_description_input_feild))
        text = "Dinesh@####1234655110"
        check_description_input.send_keys(text * 10)
        actions = ActionChains(self.driver)
        actions.move_by_offset(50, 50)
        actions.click().perform()

        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_in_description_feild_exceeds_200_char = wait.until(
            EC.presence_of_element_located(self.check_error_messsage_in_description_feild))

        if error_message_in_description_feild_exceeds_200_char.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_in_description_feild_exceeds_200_char).perform()
            # Capture the text of the error message
            error_message_text = error_message_in_description_feild_exceeds_200_char.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Maximum 200 characters allowed"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("error message not displayed")

        # self.Taxability_dropdown = (By.XPATH, '//input[@id=":r0:" and @name="taxability"]')
        # self.Taxability_drop_down_link = (By.XPATH, '//i[@class="fi fi-ss-angle-small-down font-size-18"]')
        # self.get_drop_down_list = (By.XPATH, '//ul[@id=":r0:-listbox"]//li')
        # self.select_exempt_element_in_Taxability_dropdown = (By.XPATH, '//li[normalize-space(text())="Exempt"]')

        # def taxability_drop_down_element(self):

        # IDs of the three dropdowns
        self.dropdown1_ID = (By.XPATH, '//input[@name= "taxability"]')
        self.dropdown1_list = (By.XPATH, '//ul[@class="MuiAutocomplete-listbox autocomplete-listbox css-ue1yok"]//li')
        self.select_not_applicable_in_first_dropdown = (By.XPATH, '(//li[normalize-space(text())="Not Applicable"])[2]')
        self.second_drop_down_ID = (By.XPATH, '//input[@name="transactionType"]')
        self.second_drop_down_ID_list = (
            By.XPATH, '//ul[@class="MuiAutocomplete-listbox autocomplete-listbox css-ue1yok"]//li')
        self.third_drop_down = (By.XPATH, '//input[@name="subTransactionType"]')
        self.third_drop_down_list = (
            By.XPATH, '//ul[@class="MuiAutocomplete-listbox autocomplete-listbox css-ue1yok"]//li')

        # def not_applicable_and_exempt(self):
        """"
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        Taxability_first_drop_down = wait.until(
            EC.presence_of_element_located(self.dropdown1_ID))
        if Taxability_first_drop_down.get_attribute("value") == "Taxable":
            print("The default value in Taxable first drop down is Taxable")
        else:
            print("The default value is not taxable")

        Taxability_first_drop_down.click()
        # print list in first dropdown based on frd
        frd_list_of_taxable = ["Not Applicable","Exempt","Nil Rated","Non-GST Supply","Taxable"]
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        Taxability_first_drop_down_list = wait.until(
            EC.presence_of_all_elements_located(self.dropdown1_list))
        for element in Taxability_first_drop_down_list:
            if element.text == frd_list_of_taxable:
                print(f'{element.text}')
            else:
                print("not equal to frd")
        # click not applicable
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        click_not_applicable_in_first_dropdown = wait.until(
            EC.presence_of_element_located(self.select_not_applicable_in_first_dropdown))
        click_not_applicable_in_first_dropdown.click()
        # check if not applicable in first drop and remaining 2 are disable
        try:
            wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
            second_drop_down_locator = wait.until(
                EC.presence_of_element_located(self.second_drop_down_ID))
            if second_drop_down_locator.is_disabled():
                print("second drop down is disabled when not applicable is selected in first drop down")
            else:
                print("second drop down is enabled when not applicable is selected in first drop down")
            wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
            third_drop_down_locator = wait.until(
                EC.presence_of_element_located(self.third_drop_down))
            if third_drop_down_locator.is_disabled():
                print("third drop down is disabled when not applicable is selected in first drop down")
            else:
                print("third drop down is enabled when not applicable is selected in first drop down")
        except AttributeError:
            pass
        # EXEMPT
        # EXEMPT AND NOT APPLICABLE
        self.exempt_locator_in_first_drop_down = (By.XPATH,'//li[normalize-space(text())="Exempt"]')
        Taxability_first_drop_down.click()
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        click_exempt_in_first_drop_down = wait.until(
            EC.presence_of_element_located(self.exempt_locator_in_first_drop_down))
        click_exempt_in_first_drop_down.click()

        second_drop_down_locator.click()
        self.click_not_applicable_in_second_drop_down = (By.XPATH,'(//li[normalize-space(text())="Not Applicable"])[1]')
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        click_not_applicable_in_second_dropdown = wait.until(
            EC.presence_of_element_located(self.click_not_applicable_in_second_drop_down))
        click_not_applicable_in_second_dropdown.click()
        time.sleep(3)
        third_drop_down_locator.click()

        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        third_drop_down_list_locator = wait.until(
            EC.presence_of_element_located(self.third_drop_down_list))
        try:
            if not third_drop_down_list_locator:
                print("no list")
        except AttributeError:
            pass
        """

        # Loop through the selections for the first dropdown
        # try:
        #     for taxability_dropdown_value in range(1, 5):  # Assuming 1 to 5 are the options in the first dropdown
        #         # Select option in the first dropdown
        #         taxability_dropdown = WebDriverWait(self.driver, 10).until(
        #             EC.presence_of_element_located(self.dropdown1_ID))
        #         taxability_dropdown.click()
        #
        #         taxability_dropdown_list = WebDriverWait(self.driver, 10).until(
        #             EC.presence_of_all_elements_located(self.dropdown1_list_ID))
        #         taxability_dropdown_list[taxability_dropdown_value].click()
        #
        #         # Loop through the selections for the second dropdown
        #         for transaction_type_value in range(1, 5):  # Assuming 1 to 5 are the options in the second dropdown
        #             # Select option in the second dropdown
        #             transaction_type_dropdown = WebDriverWait(self.driver, 10).until(
        #                 EC.presence_of_element_located(self.dropdown2_ID))
        #             transaction_type_dropdown.click()
        #
        #             transaction_type_dropdown_list = WebDriverWait(self.driver, 10).until(
        #                 EC.presence_of_all_elements_located(self.dropdown2_list_ID))
        #             transaction_type_dropdown_list[transaction_type_value].click()
        #
        #             # Wait for a short time to allow the third dropdown to populate
        #             time.sleep(1)
        #
        #             # Select option in the third dropdown
        #             sub_transaction_type_dropdown = WebDriverWait(self.driver, 10).until(
        #                 EC.presence_of_element_located(self.dropdown3_ID))
        #             sub_transaction_type_dropdown.click()
        #
        #             sub_transaction_type_dropdown_list = WebDriverWait(self.driver, 10).until(
        #                 EC.presence_of_all_elements_located(self.dropdown3_list_name))
        #             # Third loop
        #             try:
        #                 for i in sub_transaction_type_dropdown_list:
        #                     print(i.text)
        #                     time.sleep(5)
        #                 print("\n")
        #
        #                 # click_on_imports = WebDriverWait(self.driver, 10).until(
        #                 #     EC.presence_of_element_located(self.click_Imports_in_drop_down))
        #                 # click_on_imports.click()
        #
        #                 if not sub_transaction_type_dropdown_list or sub_transaction_type_dropdown_list.is_disabled():
        #                     print("no list in dropdown")
        #                     pass
        #                 # except AttributeError:
        #                 #     pass
        #
        #             except (StaleElementReferenceException,TimeoutException,
        #                     NoSuchElementException,ElementClickInterceptedException,
        #                     AttributeError):
        #                 pass
        #
        # except (StaleElementReferenceException, TimeoutException,AttributeError):
        #     pass

        self.Reverse_charge_Applicability = (
            By.XPATH, '//label[normalize-space(text())="Reverse Charge Applicability"]')
        self.click_taxable_from_list = (By.XPATH, '//li[normalize-space(text())="Taxable"]')
        self.check_taxable_element_in_first_dropdown = (By.XPATH, '//li[normalize-space(text())="Taxable"]')

    def reserve_charge_applicability_button(self):
        try:
            wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
            taxability_locator = wait.until(
                EC.presence_of_element_located(self.dropdown1_ID))
            taxability_locator.click()

            self.select_exempt_element_in_Taxability_dropdown = (By.XPATH, '//li[normalize-space(text())="Exempt"]')
            wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                                 ignored_exceptions=[Exception])
            Exempt_element_in_first_drop_down = wait.until(
                EC.presence_of_element_located(self.select_exempt_element_in_Taxability_dropdown))
            Exempt_element_in_first_drop_down.click()

            wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
            reserve_charge_applicability_locator = wait.until(
                EC.presence_of_element_located(self.Reverse_charge_Applicability))

            try:
                if reserve_charge_applicability_locator.is_enabled():
                    print("reverse charge is enabled")
                else:
                    print("reverse charge is disabled")

            except AttributeError as e:
                print(f"Exception:{e}")

            time.sleep(5)
            taxability_locator.click()

            wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
            Taxable_in_Taxability_dropdown = wait.until(
                EC.presence_of_element_located(self.check_taxable_element_in_first_dropdown))
            Taxable_in_Taxability_dropdown.click()

            if taxability_locator.get_attribute("value") == "Taxable":
                if reserve_charge_applicability_locator.is_enabled():
                    print("the reverse charge field is in the enabled state")
                    reserve_charge_applicability_locator.click()
                else:
                    print("The Reverse field and ineligible input credit are in a disabled state")
            else:
                print("the value is not taxable")

        except (Exception, TimeoutException, AttributeError) as e:
            print(f"Exception: {e}")
            pass

        self.check_ineligible_for_input_credit_locator = (
            By.XPATH, '(//div[@class="p-checkbox-box"])[2]')

    def check_ineligible_for_input_credit(self):

        try:
            wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
            taxability_locator = wait.until(
                EC.presence_of_element_located(self.dropdown1_ID))
            taxability_locator.click()

            self.select_exempt_element_in_Taxability_dropdown = (By.XPATH, '//li[normalize-space(text())="Exempt"]')
            wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
            Exempt_element_in_first_drop_down = wait.until(
                EC.presence_of_element_located(self.select_exempt_element_in_Taxability_dropdown))
            Exempt_element_in_first_drop_down.click()
            time.sleep(3)

            wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
            check_ineligible_for_input_credit_element = wait.until(
                EC.presence_of_element_located(self.check_ineligible_for_input_credit_locator))
            try:
                if check_ineligible_for_input_credit_element.is_disabled():
                    print("check_ineligible_for_input_credit_element is disabled")
                else:
                    print("check_ineligible_for_input_credit_element is enabled")
            except AttributeError as e:
                print(f"Exception: {e}")

            time.sleep(5)
            taxability_locator.click()
            time.sleep(3)
            wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
            Taxable_in_Taxability_dropdown = wait.until(
                EC.presence_of_element_located(self.check_taxable_element_in_first_dropdown))
            Taxable_in_Taxability_dropdown.click()

            time.sleep(5)
            if taxability_locator.get_attribute("value") == "Taxable":
                if check_ineligible_for_input_credit_element.is_enabled():
                    print("the ineligible checkbox is enabled after selecting taxable")
                    check_ineligible_for_input_credit_element.click()
                else:
                    print("the checkbox is in a disabled state")
            else:
                print("the taxable element is not selected")
        except (StaleElementReferenceException, ElementClickInterceptedException, NoSuchElementException,
                ElementNotInteractableException, TimeoutException) as ineligible:
            print(f"Exception:{ineligible}")
            pass
        self.check_calculation_type_on_value_button = (By.XPATH, '(//div[@class="p-radiobutton-box"])[1]')
        self.click_Non_Add_valorem_cess = (By.XPATH, '(//div[@class="p-checkbox-box"])[3]')

    def check_calculation_type_on_value_button_locator(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        non_add_valorem_cess_locator = wait.until(
            EC.presence_of_element_located(self.click_Non_Add_valorem_cess))
        try:
            if non_add_valorem_cess_locator.is_enabled():
                print("it is in enable position when on value is not selected")
            else:
                print("it is in disabled position when on value is not selected")
        except AttributeError:
            pass

        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        check_calculation_type_on_value_element = wait.until(
            EC.presence_of_element_located(self.check_calculation_type_on_value_button))
        if check_calculation_type_on_value_element.is_selected():
            print("default it is in selected state")
        else:
            check_calculation_type_on_value_element.click()
            print("it is selected after clicking")
        time.sleep(5)
        if check_calculation_type_on_value_element.is_selected():
            if non_add_valorem_cess_locator.is_enabled():
                print("after selecting the on value value then only non add valorem cess is enabled")
                non_add_valorem_cess_locator.click()
            else:
                print("before selecting the on value value then only non add valorem cess is enabled")
        else:
            print("the calculation type is not selected")
        # rate per unit
        self.rate_per_unit_element = (By.XPATH, '//input[@name="ratePerUnit"]')
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        rate_per_unit_element_locator = wait.until(
            EC.presence_of_element_located(self.rate_per_unit_element))
        if rate_per_unit_element_locator.get_attribute("value") == "0":
            print(f"default value is {0}")
        else:
            print(f"default value is not {0}")

        if non_add_valorem_cess_locator.is_selected():
            if rate_per_unit_element_locator.is_displayed():
                if rate_per_unit_element_locator.is_enabled():
                    try:
                        rate_per_unit_element_locator.send_keys("dinesh @@@@@@ ---")
                    except (TimeoutException, AttributeError):
                        rate_per_unit_element_locator.send_keys("12345666666")
                else:
                    print("rate per unit is disabled")
            else:
                print("rate per unit is not displayed")
        else:
            print("rate per unit is not selected")

        self.check_values_for_on_value_list = (
            By.XPATH, '//input[@class="form-control  h-40px  f-c-b bg-white" and @id="lefticon"]')
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        check_values_for_on_value_list_locator = wait.until(
            EC.presence_of_all_elements_located(self.check_values_for_on_value_list))
        try:
            for element in check_values_for_on_value_list_locator:
                if element.is_enabled() and not element.get_attribute("readonly"):
                    print("enabled")
                else:
                    print("disabled")
        except AttributeError:
            pass

        # IGST
        self.IGST_placeholder_and_default_value = (
            By.XPATH, '//input[@class= "form-control  h-40px  f-c-b bg-white" and @name="onValue.iGST"]')
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        IGST_placeholder_and_default_value_locator = wait.until(
            EC.presence_of_element_located(self.IGST_placeholder_and_default_value))
        IGST_placeholder_and_default_value_locator1 = IGST_placeholder_and_default_value_locator.get_attribute("value")
        Expected_value = "0"
        if IGST_placeholder_and_default_value_locator1 == Expected_value:
            print(f"The default value is:,{IGST_placeholder_and_default_value_locator1}")
        else:
            print(f"The default value is not: ,{0}")

        IGST_placeholder_and_default_value_locator.send_keys("12.444444")

        # wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        # error_message_for_wrong_date_applicablefrom_feild = wait.until(
        #     EC.presence_of_element_located(self.check_error_message_in_applicable_from_in_revise_rate))
        #
        # if error_message_for_wrong_date_applicablefrom_feild.is_displayed():
        #     actions = ActionChains(self.driver)
        #     actions.move_to_element(error_message_for_wrong_date_applicablefrom_feild).perform()
        #     # Capture the text of the error message
        #     error_message_text = error_message_for_wrong_date_applicablefrom_feild.get_attribute("aria-label")
        #     # Expected error message
        #     expected_error_message = "Please enter valid date"  # Replace with your expected error message
        #     if error_message_text == expected_error_message:
        #         print("Validation error message matches the expected error message:", error_message_text)
        #     else:
        #         print("Validation error message does not match the expected error message. Actual:",
        #               error_message_text)
        # else:
        #     print("validation message in Transcation Type is not displayed")

        IGST_placeholder_and_default_value_locator.send_keys(Keys.CONTROL + "a")
        IGST_placeholder_and_default_value_locator.send_keys(Keys.DELETE)
        IGST_placeholder_and_default_value_locator.send_keys("10")

        self.sgst_input_feild = (By.XPATH, '//input[@placeholder="Enter SGST" and @name="onValue.sGST"]')
        self.cgst_input_feild = (By.XPATH, '//input[@placeholder="Enter CGST" and @name="onValue.cGST"] ')

        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        sgst_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.sgst_input_feild))
        # checking SGST Feild
        try:
            if sgst_input_feild_locator.is_disabled():
                print("disabled")
                attribute = IGST_placeholder_and_default_value_locator.get_attribute("value")
                attribute1 = sgst_input_feild_locator.get_attribute("value")

                if attribute1 == attribute / 2:
                    print("the logic is implemented that based on IGST value,the Sgst is half of IGST")
                else:
                    print("not equal")
            else:
                print("The SGST Feild is in Disable state")
        except AttributeError:
            pass

        # checking CGST Feild
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Cgst_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.cgst_input_feild))
        try:
            if Cgst_input_feild_locator.is_disabled():
                print("disabled")
                attribute = IGST_placeholder_and_default_value_locator.get_attribute("value")
                attribute1 = Cgst_input_feild_locator.get_attribute("value")

                if attribute1 == attribute / 2:
                    print("the logic is implemented that based on IGST value,the Cgst is half of IGST")
                else:
                    print("not equal")
            else:
                print("The CGST Feild is in Disable state")
        except AttributeError:
            pass

        # CESS INPUT FEILD
        self.check_cess_input_feild_placeholder = (
            By.XPATH, '//input[@placeholder="Enter CESS" and @name="onValue.cess"]')
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Cess_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.check_cess_input_feild_placeholder))
        Cess_input_feild_locator.send_keys("100000000000000000000000000")

        self.click_on_slab_rates_feild = (By.XPATH, '(//div[@class="p-radiobutton-box"])[2]')
        self.check_table_based_on_slab_rates_feild = (
            By.XPATH, '//div[@class="card table-vch-card no-card-bg"]/div/div/table/thead/tr/th')

    def slab_rates_feild(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        click_on_slab_rates_feild_locator = wait.until(
            EC.presence_of_element_located(self.click_on_slab_rates_feild))
        click_on_slab_rates_feild_locator.click()

        # check table based on slab-rates radio button
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        click_on_slab_rates_feild_locator = wait.until(
            EC.presence_of_all_elements_located(self.check_table_based_on_slab_rates_feild))
        for element in click_on_slab_rates_feild_locator:
            print(element.text)
            time.sleep(3)
        self.driver.implicit_wait(10)
        try:
            if click_on_slab_rates_feild_locator.is_displayed():
                print("displayed before clicking")
            else:
                print("not displayed")

        except (
                StaleElementReferenceException, TimeoutException, NoSuchElementException,
                ElementClickInterceptedException):
            pass
        self.driver.implicit_wait(10)

        if click_on_slab_rates_feild_locator.click():
            if click_on_slab_rates_feild_locator.is_displayed():
                print("displayed after clicking slab-rates radio button")
            else:
                print("else table not displayed")
        else:
            print("Not clicked")

        # consider check-box
        self.check_consider_check_box = (
            By.XPATH, '//div[@class ="p-checkbox-box p-focus"]/span[@class="p-checkbox-icon p-c"]')
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        click_on_slab_rates_feild_locator = wait.until(
            EC.presence_of_element_located(self.check_consider_check_box))
        if click_on_slab_rates_feild_locator.is_selected():
            print("defaulty the check box is checked")
        else:
            print("defaulty it is unchecked position")

        click_on_slab_rates_feild_locator.click()

        self.start_unit_price = (
            By.XPATH, '//input[@class="form-control h-40px f-c-b bg-white" and @name="slabWiseRate[0].startUnitPrice"]')

    def check_boxes_of_slab_rates(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        click_on_start_unit_price_locator = wait.until(
            EC.presence_of_element_located(self.start_unit_price))
        placeholder = click_on_start_unit_price_locator.get_attribute("placeholder")
        if placeholder is not None:
            print(f"the placeholder is:,{placeholder}")
            Expected = "Amount"
            if placeholder == Expected:
                print("both are equal")
            else:
                print("both are not equal")
        else:
            print("the place holder is not available")
        if click_on_start_unit_price_locator.get_attribute("value") == "0":
            print("the default value is 0")
        else:
            print("the default value is not 0")

        try:
            click_on_start_unit_price_locator.send_keys(Keys.CONTROL + "a")
            time.sleep(3)
            click_on_start_unit_price_locator.send_keys(Keys.DELETE)
            time.sleep(3)

            input_text = "Dineshkumar@@@@@@      --------+++"
            click_on_start_unit_price_locator.send_keys(input_text)

            if click_on_start_unit_price_locator.get_attribute("value") == input_text:
                print("alphanumeric is allowing")
            else:
                print("the alphanumeric values are not allowing")


        except Exception as e:
            print(f"Exception occurred: {e}")
            pass

        click_on_start_unit_price_locator.send_keys("1000")
        # check keyboard navigation
        click_on_start_unit_price_locator.send_keys(Keys.TAB)

        self.check_end_unit_price = (
            By.XPATH, '//input[@class="form-control h-40px f-c-b bg-white" and @name="slabWiseRate[0].endUnitPrice"]')
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        check_end_price_locator = wait.until(
            EC.presence_of_element_located(self.check_end_unit_price))
        check_end_price_locator.get_attribute("placeholder")
        if check_end_price_locator.get_attribute("placeholder") is not None:
            print("placeholder is available")
        else:
            print("placeholder is not available")

        # for alphanumeric and special and negative values
        input1 = "-1"
        check_end_price_locator.send_keys(input1)
        if check_end_price_locator.get_attribute("value") == input1:
            print("both are equal")
        else:
            print("both are not equal")
        check_end_price_locator.send_keys("100")

        # CHECKING ENDPRICE VALUE SHOULD BE LESS THAN START UNIT PRICE

        if click_on_start_unit_price_locator.get_attribute("value") < check_end_price_locator.get_attribute("value"):
            print("it is correct")
        else:
            print("it is not correct")

        # self.check_taxability_dropdown_in_slab_rates = (
        #     By.XPATH, '//input[@name="slabWiseRate[0].taxability" and @role = "combobox"]')

        self.click_taxability_drop_down_in_slab_rates = (
            By.XPATH, '//i[@class="fi fi-ss-angle-small-down font-size-18"]')
        self.check_list_in_taxability_drop_down = (
            By.XPATH, '//span[normalize-space(text()) = "09012190-GST PURCHASE"]')
        self.check_taxability_in_drop_down = (By.XPATH, '//input[@name="slabWiseRate[0].taxability"]')
        self.slab_rates_taxability_click_No = (
            By.XPATH, '//li[@class="MuiAutocomplete-option" and  @id = "CPL10-option-1" and text() = "No"]')
        self.slab_rates_in_drop_down_click_yes = (
            By.XPATH, '//li[@class="MuiAutocomplete-option" and  @id = "CPL10-option-0" and text() = "Yes"]')

        self.igst_in_taxation_slab_rates = (By.XPATH,
                                            '//input[@name="slabWiseRate[0].iGST" and @id="CPL20" and @class="form-control h-40px f-c-b bg-white"]')
        self.cgst_in_taxation_in_slab_rates = (By.XPATH,
                                               '//input[@name="slabWiseRate[0].cGST" and @id="CPL20" and @class="form-control h-40px f-c-b bg-white"]')
        self.sgst_in_taxation_in_slab_rates = (By.XPATH,
                                               '//input[@name="slabWiseRate[0].sGST" and @id="CPL20" and @class="form-control h-40px f-c-b bg-white"]')
        self.cess_input_feild_in_slab_rates = (By.XPATH, '//input[@name="slabWiseRate[0].cess"]')

    def check_Taxability_and_all_check_boxes_in_slab_rates(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        check_taxability_in_drop_down_locator = wait.until(
            EC.presence_of_element_located(self.check_taxability_in_drop_down))
        attribute = check_taxability_in_drop_down_locator.get_attribute("value")
        Expected = "yes"
        if attribute == Expected:
            print(f"The default value is:,{attribute}")
        else:
            print("the default value is not yes")

        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        check_taxability_drop_down_locator = wait.until(
            EC.presence_of_element_located(self.click_taxability_drop_down_in_slab_rates))

        check_taxability_drop_down_locator.click()

        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        check_taxability_drop_down_click_No = wait.until(
            EC.presence_of_element_located(self.click_taxability_drop_down_in_slab_rates))
        check_taxability_drop_down_click_No.click()
        # IGST
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        IGST = wait.until(
            EC.presence_of_element_located(self.igst_in_taxation_slab_rates))
        # CGST
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        CGST = wait.until(
            EC.presence_of_element_located(self.cgst_in_taxation_in_slab_rates))
        # SGST
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        SGST = wait.until(
            EC.presence_of_element_located(self.sgst_in_taxation_in_slab_rates))
        # CESS
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        CESS = wait.until(
            EC.presence_of_element_located(self.cess_input_feild_in_slab_rates))

        if check_taxability_in_drop_down_locator.get_attribute("value") == "No":
            if IGST.is_disabled() and CGST.is_disabled() and SGST.is_disabled() and CESS.is_disabled():
                print("IGST and CGST and CGST are in disable state when we select 'no' in taxability dropdown")
            else:
                print("IGST and CGST and CGST are in enable state when we select 'no' in taxability dropdown")
        else:
            print("No value is not selected in Taxability dropdown")
        # AGAIN CLICK ON DROP DOWN FOR YES
        check_taxability_drop_down_locator.click()

        # CLICK ON YES
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        check_taxability_drop_down_click_No = wait.until(
            EC.presence_of_element_located(self.slab_rates_in_drop_down_click_yes))
        check_taxability_drop_down_click_No.click()

        if check_taxability_in_drop_down_locator.get_attribute("value") == "Yes":
            if IGST.is_enabled() and CGST.is_enabled() and SGST.is_enabled() and CESS.is_enabled():
                print("IGST and CGST and CGST are in enable state when we select 'yes' in taxability dropdown")
            else:
                print("IGST and CGST and CGST are in disable state when we select 'yes' in taxability dropdown")
        else:
            print("No value is not selected in Taxability dropdown")

        # IGST PLACEHOLDER AND DEFAULT VALUE AND ALL VALIDATIONS
        placeholder = IGST.get_attribute("placeholder")

        if placeholder is not None:
            print(f"The placeholder value is {placeholder}")
        else:
            print("The placeholder does not exist")

        Expected_value = "0"
        if IGST.get_attribute("value") == Expected_value:
            print("the default value is 0")
        else:
            print("the default is not 0")

        Expected_value = "0"
        if CGST.get_attribute("value") == Expected_value:
            print("the default value is 0")
        else:
            print("the default is not 0")
        IGST.send_keys("10")
        attribute_Igst = IGST.get_attribute("value")
        attribute_cgst = CGST.get_attribute("value")
        attribute_sgst = SGST.get_attribute("value")
        if attribute_Igst == attribute_cgst / 2 + attribute_sgst / 2:
            print("The sum of sgst and cgst is equal to igst")
        else:
            print("The sum of sgst and cgst is not equal to igst")
