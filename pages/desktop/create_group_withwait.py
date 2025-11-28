import time

from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common import NoSuchElementException, TimeoutException, StaleElementReferenceException, \
    ElementClickInterceptedException, WebDriverException
from selenium.webdriver.support import expected_conditions as EC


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


class Create_group:
    def __init__(self, driver):

        (self.click_X_button_in_Tax_History, self.click_close_Close_button_in_Tax_history,
         self.check_Horizantal_scrolling_Left_Tax_history,
         self.check_Horizantal_scrolling_Right_Tax_history, self.Input_credit_eligibility,
         self.reverse_charge_applicability_drop_down, self.check_reverse_charge_applicability,
         self.close_button_for_gst, self.click_on_TDS_in_statutory,
         self.check_mandatory_star_in_Nature_of_payment_TDS_in_GST_in_Group,
         self.check_nature_of_payment_drop_down_in_TDS_in_GST_in_groups,
         self.check_mandatory_star_in_Applicable_from, self.check_description_in_Tax_history) = [None] * 13

        self.driver = driver
        self.sign_in_page_Toast_message = (
            By.XPATH, '//div[normalize-space(text())="Welcome back! You have successfully signed in."]')
        self.click_on_select_organisation_drop_down = (
            By.XPATH, '(//span[@class="p-dropdown-trigger-icon p-clickable pi pi-chevron-down"])[1]')
        self.select_mahaveer_beauties_data_dropdown = (
            By.XPATH,
            '(//div[normalize-space(text())="MAHAVIR BEAUTY CENTER CR7"])[1]')
        self.click_on_create_button = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_on_masters = (By.XPATH, '//button[@ id="MODULE0"]')
        self.click_on_groups_button = (By.ID, 'SUB_MODULE1')
        self.check_mandatory_star_in_dropdown_locator = (
            By.XPATH, '(//div[@class="col-xxl-6 col-xl-6 col-lg-6 col-md-6 col-sm-6 form-mb-24"])[1]')
        self.check_placeholder_in_group_name = (By.XPATH, '//input[@name="name"]')
        self.check_error_message_validation_for_wrong_input = (
            By.XPATH, '(//div[@class="error-div-parent"]/i)[2]')
        self.get_place_holder_in_undergroup_dropdown = (By.XPATH, "//input[@name='parentGroup']")
        self.getlist_in_undergroup_dropdown_elements = (By.XPATH, '//ul[@id="G2-listbox"]//li')
        self.click_capital_account_in_scroll_down = (By.XPATH, '//li[normalize-space(text())="Primary"]')
        self.click_indirect_expenses_dropdown = (By.XPATH, '//li[normalize-space(text())="Indirect Expenses"]')
        self.check_validation_error_message_in_under_group_dropdown = (
            By.XPATH, '(//div[@class="error-div-parent"]/i)')
        self.click_on_configurations = (By.XPATH, '//span[normalize-space(text())="Alt+2"]')
        self.click_on_schedule3_in_mainpage = (By.NAME, "scheduleIIIGroup")
        self.click_on_alas_in_main_page = (By.NAME, "alias")
        self.click_alias_checkbox = (By.XPATH, '//div[@class="p-checkbox-box p-focus"]')
        self.click_schedule3_checkbox = (By.XPATH, '(//div[@class="p-checkbox-box"])[2]')
        self.close_button_check_box = (By.ID, "ConfigButton1")
        self.click_on_nature_of_group = (By.NAME, 'natureOfGroup')
        self.nature_of_group_list = (By.XPATH, '//ul[@id="G3-listbox"]//li')
        self.click_on_statutory = (By.XPATH, '//li[normalize-space(text())="Statutory"]')
        self.click_on_in_nature_of_group = (By.XPATH, '//li[normalize-space(text())="Income"]')
        self.select_loans_and_advances_in_under_group_dropdown = (
            By.XPATH, '(//li[normalize-space(text())= "Loans & Advances (Asset)"])[1]')
        self.click_on_statutory_locator = (By.XPATH, '//li[normalize-space(text())="Statutory"]')
        self.select_statutory_items_inside_gst_dropdown = (By.XPATH, '(//div[@class="row"])[6]/div/div')
        self.select_rate_history_button = (By.XPATH, '//button[@id="rateH"]')
        self.click_on_gst_enable_toggle_button = (By.XPATH, '//span[@class="p-inputswitch-slider"]')
        self.select_on_Applicable_from_in_gst_drop_down = (By.ID, "StatutoryGstInput2")
        self.tax_history_mandatory_star_in_gst = (By.XPATH, '//th[normalize-space(text())="Applicable From"]')
        self.applicable_from_button_in_Tax_history_in_GST = (By.ID, "taxRateItem10")
        self.error_message_for_empty_input_in_tax_history_in_Applicable_from = (
            By.XPATH, '(//i[@aria-label="Enter a Valid Effective From Date"])[1]')
        self.error_message_in_applicable_from_prior_to_books_begging_from = (
            By.XPATH, '//i[@aria-label="Applicable from date cannot be prior to Books beginning from"]')
        self.click_on_description_Tax_history_in_gst = (By.ID, 'taxRateItem40')
        self.check_error_message_for_description_in_tax_history = (
            By.XPATH, '//i[@aria-label="The maximum characters allowed is 200 characters."]')
        self.check_HSN_code = (By.NAME, 'taxRateHistory[0].hsnNumber')
        self.check_error_validation_message_for_hsn_code_emptyvalue = (
            By.XPATH, '(//i[@aria-label="This field is required"])[1]')
        self.transcation_type_mandatory_star_in_GST = (
            By.XPATH, "(//th[@style='min-width: 200px;'])[4]/span[text()='*']")
        self.transcation_type_input_feild = (By.ID, "taxRateItem60")
        self.error_message_in_transcation_type = (By.XPATH, '(//i[@aria-label="This field is required"])[1]')
        self.Get_Transcation_Type_list_Transcation_Type_dropdown = (By.XPATH, '//ul[@id="taxRateItem60-listbox"]//li')
        self.check_mandatory_star_in_taxability = (By.XPATH, '(//th[@style="min-width: 200px;"])[5]')
        self.taxability_input_feild = (By.ID, 'taxRateItem70')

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

    def Click_on_masters(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])
        click_on_masters_element = wait.until(
            EC.presence_of_element_located(self.click_on_masters))
        click_on_masters_element.click()

    def Click_on_groups_button(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])
        click_on_groups_button_element = wait.until(
            EC.presence_of_element_located(self.click_on_groups_button))
        click_on_groups_button_element.click()

    def Check_mandatory_star_in_dropdown(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])
        mandatory_star = wait.until(
            EC.presence_of_element_located(self.check_mandatory_star_in_dropdown_locator))
        if '*' in mandatory_star.text:
            print("mandatory star is present")
        else:
            print("mandatory star is not present")

    def Check_place_holder_in_group_name(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])
        check_placeholder = wait.until(
            EC.presence_of_element_located(self.check_placeholder_in_group_name)).get_attribute("placeholder")
        if check_placeholder is not None:
            print(f"the placeholder is:{check_placeholder}")
        else:
            print("placeholder is not present")

    def check_alpha_numeric_special_allowed(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        check_alpah_numeric = wait.until(EC.presence_of_element_located(self.check_placeholder_in_group_name))
        check_alpah_numeric.send_keys("Hello123!@#")
        check_alpah_numeric.send_keys(Keys.ENTER)

        # error_message_element = wait.until(
        #     EC.presence_of_element_located(self.check_error_message_validation_for_wrong_input))
        #
        # if error_message_element.is_displayed():
        #     error_message = error_message_element.text
        #     print(f"Input validation error: {error_message}")
        # else:
        #     print("Input successful. No validation error.")

    # def check_validation_message_error(self, empty):
    #     wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
    #     check_placeholder = wait.until(EC.presence_of_element_located(self.check_placeholder_in_group_name))
    #     check_placeholder.send_keys(Keys.CONTROL + "a")
    #     check_placeholder.send_keys(Keys.DELETE)
    #     check_placeholder.send_keys(empty)
    #     check_placeholder.send_keys(Keys.ENTER)
    #
    #     wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[TimeoutException])
    #     validation_message = wait.until(
    #         EC.visibility_of_element_located(self.check_error_message_validation_for_wrong_input)
    #     )
    #     if validation_message.is_displayed():
    #         expected_validation_message = "This field is required"
    #         # Move to the validation message element
    #         ActionChains(self.driver).move_to_element(validation_message).perform()
    #         actual_validation_message = validation_message.text
    #         print(f'Success: Validation message "{actual_validation_message}" is displayed')
    #         if actual_validation_message == expected_validation_message:
    #             print("Actual and expected validation messages match.")
    #         else:
    #             print("Error: Actual and expected validation messages do not match.")
    #     else:
    #         print("Error: Validation message is not displayed")

    # def check_key_board_navigation_in_group_name(self):
    #     wait = WebDriverWait(self.driver, 10, poll_frequency=3,
    #                          ignored_exceptions=[Exception])
    #     check_placeholder = (wait.until(
    #         EC.presence_of_element_located(self.check_placeholder_in_group_name)).send_keys(
    #         Keys.CONTROL + "a").send_keys(Keys.DELETE).send_keys(Keys.TAB))
    #
    #     if 'keyboard navigation' in check_placeholder.get_attribute('value'):
    #         print("Keyboard navigation is present")
    #     else:
    #         print("Keyboard navigation is not present")

    def Get_place_holder_in_undergroup_dropdown_element(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])

        check_placeholder_under_group_dropdown = wait.until(
            EC.presence_of_element_located(self.get_place_holder_in_undergroup_dropdown)
        ).get_attribute("placeholder")

        if check_placeholder_under_group_dropdown is not None:
            print(f"the placeholder is: {check_placeholder_under_group_dropdown}")
        else:
            print("placeholder is not present")

    def check_error_message_in_dropdown(self, undergroupempty):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        check_placeholder_under_group_dropdown = wait.until(
            EC.presence_of_element_located(self.get_place_holder_in_undergroup_dropdown))
        check_placeholder_under_group_dropdown.click()
        # Use the element directly for interaction, without chaining send_keys
        check_placeholder_under_group_dropdown.send_keys(undergroupempty)
        check_placeholder_under_group_dropdown.send_keys(Keys.TAB)

        # error_msg = wait.until(
        #     EC.presence_of_element_located(self.check_validation_error_message_in_under_group_dropdown)
        # ).find_element(By.XPATH, '//div[@class="error-div-parent"]/i')

        error_message = wait.until(
            EC.presence_of_element_located(self.check_validation_error_message_in_under_group_dropdown)
        )

        if error_message.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message).perform()

            # Capture the text of the error message
            error_message_text = error_message.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "This field is required"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)

    def check_all_drown_elements_list_with_frd_element(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        #
        # try:
        check_placeholder_under_group_dropdown = wait.until(
            EC.presence_of_element_located(self.get_place_holder_in_undergroup_dropdown))
        check_placeholder_under_group_dropdown.click()
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception, StaleElementReferenceException])

        check_all_drown_elements_list_with_frd = wait.until(
            EC.presence_of_all_elements_located(self.getlist_in_undergroup_dropdown_elements))

        print(len(check_all_drown_elements_list_with_frd))
        for element1 in check_all_drown_elements_list_with_frd:
            # Simulate the hover operation using JavaScript (instead of click)
            self.driver.execute_script("arguments[0].dispatchEvent(new Event('mouseover', {'bubbles': true}));",
                                       element1)
            # Print information about the element as if it were clicked
            WebDriverWait(self.driver, 30).until(EC.visibility_of(element1))
            print("Simulated click on element: ", element1.text)
            self.driver.refresh()

        # for element1 in check_all_drown_elements_list_with_frd:
        #     print(element1.click())
        #     time.sleep(5)
        # time.sleep(5)
        # for element in check_all_drown_elements_list_with_frd:
        #     print(element.text)
        #     time.sleep(5)

        # Scroll Down
        scrollDown = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception]).until(
            EC.visibility_of_element_located(self.click_capital_account_in_scroll_down))

        # Scroll to the scrollDown element
        self.driver.execute_script("arguments[0].scrollIntoView();", scrollDown)
        time.sleep(5)

        # Wait for the scrollUp element to be present and visible
        scrollUp = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception]).until(
            EC.visibility_of_element_located(self.click_indirect_expenses_dropdown))

        # Scroll to the scrollUp element
        self.driver.execute_script("arguments[0].scrollIntoView();", scrollUp)

        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception, StaleElementReferenceException])

        click_primary_element_in_drop_down = wait.until(
            EC.presence_of_element_located(self.click_capital_account_in_scroll_down))

        click_primary_element_in_drop_down.click()

        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception, StaleElementReferenceException])
        check_placeholder_under_group_dropdown = wait.until(
            EC.presence_of_element_located(self.get_place_holder_in_undergroup_dropdown)
        )
        # placeholder = check_placeholder_under_group_dropdown.get_attribute("value")
        placeholder = check_placeholder_under_group_dropdown.get_property('value')
        # placeholder = check_placeholder_under_group_dropdown.get_attribute("id")
        print(placeholder)

        if placeholder == "Primary":
            wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                                 ignored_exceptions=[Exception, StaleElementReferenceException])
            click_on_nature_of_group_dropdown = wait.until(
                EC.presence_of_element_located(self.click_on_nature_of_group))
            if click_on_nature_of_group_dropdown.is_displayed():
                time.sleep(5)
                if click_on_nature_of_group_dropdown.is_enabled():
                    print("dropdown enabled")
                    select_nature_of_group_list = wait.until(
                        EC.presence_of_all_elements_located(self.nature_of_group_list))
                    for element in select_nature_of_group_list:
                        print(element.text)
                        time.sleep(3)
                else:
                    print("disabled")
            else:
                print("not displayed")
        else:
            print("primary not selected")

        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception, StaleElementReferenceException])
        check_placeholder_under_group_dropdown_income_selection = wait.until(
            EC.presence_of_element_located(self.click_on_in_nature_of_group))
        self.driver.refresh()
        check_placeholder_under_group_dropdown_income_selection.click()
        time.sleep(5)

        # except (StaleElementReferenceException, WebDriverException):
        #     pass

    def Click_on_configurations(self):
        try:
            wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                                 ignored_exceptions=[Exception, ElementClickInterceptedException])
            check_schedule3_dropdown_before = wait.until(
                EC.presence_of_element_located(self.click_on_schedule3_in_mainpage))
            check_alias_dropdown_before = wait.until(
                EC.presence_of_element_located(self.click_on_alas_in_main_page))

            print("schedule3 enabled" if check_schedule3_dropdown_before.is_enabled() else "schedule3 disabled")
            print("alias enabled" if check_alias_dropdown_before.is_enabled() else "alias disabled")

            # Click on configurations
            wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
            wait.until(EC.presence_of_element_located(self.click_on_configurations)).click()
            time.sleep(3)

            # Switch to the last pop-up window
            switchingToPopUpWindow = self.driver.window_handles[-1]
            self.driver.switch_to.window(switchingToPopUpWindow)
            print('popup window handle:', switchingToPopUpWindow)

            # Wait for the element to be clickable and then click on alias
            click_on_alias = wait.until(EC.presence_of_element_located(self.click_alias_checkbox))
            click_on_alias.click()

            # Wait for the element to be clickable and then click on schedule3
            click_on_schedule3 = wait.until(EC.presence_of_element_located(self.click_schedule3_checkbox))
            click_on_schedule3.click()

            # Uncomment this section if needed, and use the existing 'wait' instance
            # Wait for the element to be clickable and then click on the close button
            click_on_close = wait.until(EC.presence_of_element_located(self.close_button_check_box))
            click_on_close.click()

            time.sleep(3)

            # if check_schedule3_dropdown_before.is_enabled():
            #     check_schedule3_dropdown_before.click()
            #     print("schedule3 enabled")
            # else:
            #     print("schedule3 disabled")
            #
            # time.sleep(4)
            if check_alias_dropdown_before.is_enabled():
                print("alias enabled")
                check_alias_dropdown_before.click()
            else:
                print("alias disabled")

            # if click_on_schedule3.is_selected() and :
            # main_window_handle = self.driver.window_handles[0]
            # self.driver.switch_to.window(main_window_handle)
            # print("main_window_handle:", main_window_handle)

            # Check if the dropdown is enabled
            # if check_schedule3_dropdown.is_enabled():
            #     print("enabled")
            # else:
            #     print("disabled")
            # else:
            #     print("Checkbox not selected")
            time.sleep(5)

        except (StaleElementReferenceException, Exception):
            pass

    def Click_on_statutory(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        check_placeholder_under_group_dropdown = wait.until(
            EC.presence_of_element_located(self.get_place_holder_in_undergroup_dropdown))
        # Click on the element in the dropdown
        # check_placeholder_under_group_dropdown.click()
        check_placeholder_under_group_dropdown.send_keys(Keys.CONTROL + "a")
        time.sleep(2)
        check_placeholder_under_group_dropdown.send_keys(Keys.DELETE)
        time.sleep(2)
        check_placeholder_under_group_dropdown.send_keys("Loans & Advances (Asset)")
        time.sleep(2)

        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        check_Loans_and_advances_under_group_dropdown = wait.until(
            EC.presence_of_element_located(self.select_loans_and_advances_in_under_group_dropdown))

        # Click on the element in the dropdown
        check_Loans_and_advances_under_group_dropdown.click()
        time.sleep(3)

        # Get the attribute value
        get_attribute_value = check_placeholder_under_group_dropdown.get_attribute("value")

        # Check the attribute value and proceed accordingly
        if get_attribute_value == "Loans & Advances (Asset)":
            print("loans and advances are selected in dropdown")
            # Wait for the statutory button and handle ElementClickInterceptedException
            wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                                 ignored_exceptions=[Exception, ElementClickInterceptedException])
            statutory_button = wait.until(
                EC.presence_of_element_located(self.click_on_statutory_locator)
            )
            # Click on the statutory button
            statutory_button.click()

            print("statutory button clicked")
            switchingToPopUpWindow = self.driver.window_handles[-1]
            self.driver.switch_to.window(switchingToPopUpWindow)
            wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                                 ignored_exceptions=[Exception, ElementClickInterceptedException])
            statutory_details_inside_popup = wait.until(
                EC.presence_of_all_elements_located(self.select_statutory_items_inside_gst_dropdown)
            )
            print(len(statutory_details_inside_popup))

            for element in statutory_details_inside_popup:
                element.is_enabled()
                element.click()
                break

        else:
            print("statutory button not clicked")

        # RATE HISTORY
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception, ElementClickInterceptedException])
        click_on_rate_history = wait.until(
            EC.presence_of_element_located(self.select_rate_history_button)

        )
        print("Rate History Enabled" if click_on_rate_history.is_enabled() else "Rate History disabled")
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception, ElementClickInterceptedException])
        Click_on_gst_enable_toggle_button = wait.until(
            EC.presence_of_element_located(self.click_on_gst_enable_toggle_button)

        )
        print("enabled" if Click_on_gst_enable_toggle_button.is_enabled() else "disabled")
        Click_on_gst_enable_toggle_button.click()
        time.sleep(7)
        # APPLICABLE FROM IN GST
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception, ElementClickInterceptedException])
        Check_applicable_from_default_value_in_gst = wait.until(
            EC.presence_of_element_located(self.select_on_Applicable_from_in_gst_drop_down))
        Check_applicable_from_default_value_in_Gst = Check_applicable_from_default_value_in_gst.get_property("value")
        print(f"Check_applicable_from_default_value_in_Gst:,{Check_applicable_from_default_value_in_Gst}")
        if Check_applicable_from_default_value_in_Gst == check_placeholder_under_group_dropdown:
            print("both are equal")
        else:
            print("Both are not equal")
        time.sleep(5)
        if Click_on_gst_enable_toggle_button.is_enabled():
            print("gst toggle button enabled and it is clicked")

            if click_on_rate_history.is_enabled():
                print("rate history enabled")
                click_on_rate_history.click()
            else:
                print("rate history disabled")
        else:
            print("toggle button disabled")
        return check_placeholder_under_group_dropdown

    def Tax_history_button_in_GST(self):

        # Wait for the presence of the mandatory star
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception, ElementClickInterceptedException])
        check_applicable_from_mandatory_star = wait.until(
            EC.presence_of_element_located(self.tax_history_mandatory_star_in_gst)
        )
        # Check if '*' is present in the text of the mandatory star element
        if '*' in check_applicable_from_mandatory_star.text:
            print("mandatory star present")
        else:
            print("mandatory star not present")

        # Wait for the presence of the applicableFrom button
        Get_placeholder_in_applicableFrom = wait.until(
            EC.presence_of_element_located(self.applicable_from_button_in_Tax_history_in_GST)
        )

        # Get the actual placeholder attribute value
        Get_Actual_placeholder = Get_placeholder_in_applicableFrom.get_attribute("placeholder")

        # Check if the placeholder attribute is not None
        if Get_Actual_placeholder is not None:
            print("placeholder is:", {Get_Actual_placeholder})
        else:
            print("placeholder does not exist")

        return Get_placeholder_in_applicableFrom

    def check_error_message_in_Tax_History_in_ApplicableFrom_Feild(self, wrongdate,
                                                                   correctdatebutnotpriortobooksbeginingfrom):

        global check_description_in_Tax_history
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        check_error_message_for_wrong_date = wait.until(
            EC.presence_of_element_located(self.applicable_from_button_in_Tax_history_in_GST)
        )
        check_error_message_for_wrong_date.click()
        check_error_message_for_wrong_date.send_keys(Keys.ENTER)

        error_message = wait.until(
            EC.presence_of_element_located(self.error_message_for_empty_input_in_tax_history_in_Applicable_from)
        )

        if error_message.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message).perform()

            # Capture the text of the error message
            error_message_text = error_message.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "Enter a Valid Effective From Date"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)

        # ENTER WRONG DATE
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        check_error_message_for_wrong_date = wait.until(
            EC.presence_of_element_located(self.applicable_from_button_in_Tax_history_in_GST)
        )
        check_error_message_for_wrong_date.send_keys(wrongdate)
        check_error_message_for_wrong_date.send_keys(Keys.ENTER)

        error_message = wait.until(
            EC.presence_of_element_located(self.error_message_for_empty_input_in_tax_history_in_Applicable_from)
        )

        if error_message.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message).perform()

            # Capture the text of the error message
            error_message_text = error_message.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "Enter a Valid Effective From Date"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
            time.sleep(5)

        # ENTER CORRECT DATE BUT PRIOR TO BOOKS BEGINING FROM
        Tax_history = self.Tax_history_button_in_GST()
        Tax_history.send_keys(Keys.CONTROL + "a")
        Tax_history.send_keys(Keys.DELETE)

        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        check_error_message_for_wrong_date = wait.until(
            EC.presence_of_element_located(self.applicable_from_button_in_Tax_history_in_GST)
        )

        time.sleep(3)
        check_error_message_for_wrong_date.send_keys(correctdatebutnotpriortobooksbeginingfrom)
        check_error_message_for_wrong_date.send_keys(Keys.ENTER)

        error_message = wait.until(
            EC.presence_of_element_located(self.error_message_in_applicable_from_prior_to_books_begging_from)
        )

        if error_message.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message).perform()

            # Capture the text of the error message
            error_message_text = error_message.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "Applicable from date cannot be prior to Books beginning from"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        # DESCRIPTION
        try:
            wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

            check_description_in_Tax_history = wait.until(
                EC.presence_of_element_located(self.click_on_description_Tax_history_in_gst)
            )

            placeholder = check_description_in_Tax_history.get_attribute("placeholder")
            if placeholder is not None:
                print("placeholder is present")
            else:
                print("placeholder is not available")

            time.sleep(3)
            # check_description_in_Tax_history.click()
            long_string = (
                "aB2cD3eF4gH5iJ6kL7mN8oP9qR0sT1uV2wX3yZ4aB5cD6eF7gH8iJ9kL0mN1oP2qR3sT4uV5wX6yZ7"
                "aB8cD9eF0gH1iJ2kL3mN4oP5qR6sT7uV8wX9yZ0aB1cD2eF3gH4iJ5kL6mN7oP8qR9sT0uV1wX2yZ3"
                "aB4cD5eF6gH7iJ8kL9mN0oP1qR2sT3uV4wX5yZ6aB7cD8eF9gH0iJ1kL2mN3oP4qR5sT6uV7wX8yZ9"
            )
            print("Length of long string:", len(long_string))
            check_description_in_Tax_history.send_keys(long_string)

            # check_description_in_Tax_history.send_keys(Keys.ENTER)
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception, TimeoutException])
            error_message_in_description_after200words = wait.until(
                EC.presence_of_element_located(self.check_error_message_for_description_in_tax_history)
            )

            if error_message_in_description_after200words.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(error_message_in_description_after200words).perform()

                # Capture the text of the error message
                error_message_text = error_message_in_description_after200words.get_attribute("aria-label")

                # Expected error message
                expected_error_message = "The maximum characters allowed is 200 characters."  # Replace with your expected error message

                if error_message_text == expected_error_message:
                    print("Validation error message matches the expected error message:", error_message_text)
                else:
                    print("Validation error message does not match the expected error message. Actual:",
                          error_message_text)
            else:
                print("Error message in description not displayed")
            time.sleep(3)
        except (TimeoutException, StaleElementReferenceException):
            pass

        check_description_in_Tax_history.send_keys(Keys.TAB)
        # CHECK HSN CODE

        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_in_HSN_without_clicking_anything = wait.until(
            EC.presence_of_element_located(self.check_error_validation_message_for_hsn_code_emptyvalue))

        if error_message_in_HSN_without_clicking_anything.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_in_HSN_without_clicking_anything).perform()

            # Capture the text of the error message
            error_message_text = error_message_in_HSN_without_clicking_anything.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "This field is required"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        time.sleep(3)

        # placeholder
        Get_HSN_placeholder = wait.until(
            EC.presence_of_element_located(self.check_HSN_code))
        placeholder = Get_HSN_placeholder.get_attribute("placeholder")
        if placeholder is not None:
            print(f"placeholder exists:,{placeholder}")
        else:
            print("place holder is not available")

        # WRONG HSN CODE CHECK VALIDATION
        Get_HSN_placeholder.send_keys("Dinesh kumar")
        time.sleep(3)
        try:
            # actions = ActionChains(self.driver)
            # actions.move_by_offset(100, 200)
            # actions.click().perform()

            wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
            error_message_in_HSN_wrong_text = wait.until(
                EC.presence_of_element_located(self.check_error_validation_message_for_hsn_code_emptyvalue)
            )

            if error_message_in_HSN_wrong_text.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(error_message_in_HSN_wrong_text).perform()

                # Capture the text of the error message
                error_message_text = error_message_in_HSN_wrong_text.get_attribute("aria-label")

                # Expected error message
                expected_error_message = "taxRateHistory[0].hsnNumber must be a `number` type"  # Replace with your expected error message

                if error_message_text == expected_error_message:
                    print("Validation error message matches the expected error message:", error_message_text)
                else:
                    print("Validation error message does not match the expected error message. Actual:",
                          error_message_text)
            else:
                print("HSN error message for alphanumeric is not displayed")
            time.sleep(10)

        except (TimeoutException, StaleElementReferenceException):
            pass
        Get_HSN_placeholder.send_keys(Keys.CONTROL + "a")
        Get_HSN_placeholder.send_keys(Keys.DELETE)
        time.sleep(5)
        Get_HSN_placeholder.send_keys("@##$$$$$$$")

        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_in_HSN_with_some_correct_text = wait.until(
            EC.presence_of_element_located(self.check_error_validation_message_for_hsn_code_emptyvalue)
        )

        if error_message_in_HSN_with_some_correct_text.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_in_HSN_with_some_correct_text).perform()

            # Capture the text of the error message
            error_message_text = error_message_in_HSN_with_some_correct_text.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "taxRateHistory[0].hsnNumber must be a `number` type"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("validation message in HSN for some text is not displayed")
        # self.driver.refresh()
        self.driver.set_page_load_timeout(5)
        import pyautogui
        pyautogui.move(10, 10)

        Get_HSN_placeholder.click()
        Get_HSN_placeholder.send_keys(Keys.CONTROL + "a")
        time.sleep(3)
        Get_HSN_placeholder.send_keys(Keys.DELETE)
        time.sleep(5)
        Get_HSN_placeholder.send_keys("12222343")
        current_value = Get_HSN_placeholder.get_attribute('value')

        # Check if the length of the input is restricted to 8 characters
        if len(current_value) == 8:
            print("Input field allows only 8 characters.")
        else:
            print("Input field does not allow more than 8 characters.")
        Get_HSN_placeholder.send_keys(Keys.TAB)

        return Get_HSN_placeholder

    def Transcation_type_in_Tax_History_in_GST_details(self):
        # mandatory star

        # Get_HSN_placeholder_from_above_tab = (self.
        #                                       check_error_message_in_Tax_History_in_ApplicableFrom_Feild(None, None))
        # Get_HSN_placeholder_from_above_tab.send_keys(Keys.TAB)

        # PLACEHOLDER CHECKING
        # wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        #
        # Transcation_Type_dropdown = wait.until(
        #     EC.presence_of_element_located(self.transcation_type_input_feild))
        # Transcation_Type_dropdown.click()
        # # Transcation_Type_dropdown.send_keys(Keys.TAB)
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_in_Transcation_type_with_empty_value = wait.until(
            EC.presence_of_element_located(self.error_message_in_transcation_type)
        )

        if error_message_in_Transcation_type_with_empty_value.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_in_Transcation_type_with_empty_value).perform()

            # Capture the text of the error message
            error_message_text = error_message_in_Transcation_type_with_empty_value.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "This field is required"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("validation message in Transcation Type is not displayed")

        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        Transcation_Type_placeholder = wait.until(
            EC.presence_of_element_located(self.transcation_type_mandatory_star_in_GST))
        Transcation_Type_placeholder1 = Transcation_Type_placeholder.get_text
        if "*" in Transcation_Type_placeholder1:
            print("mandatory star presents")
        else:
            print("mandatory star not present")

        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        Transcation_Type_dropdown = wait.until(
            EC.presence_of_element_located(self.transcation_type_input_feild))
        Transcation_Type_dropdown.click()

        # CHECK LIST IN DROPDOWN
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        Transcation_Type_dropdown_list = wait.until(
            EC.presence_of_all_elements_located(self.Get_Transcation_Type_list_Transcation_Type_dropdown))
        print(len(Transcation_Type_dropdown_list))
        for element in Transcation_Type_dropdown_list.text:
            wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

            Transcation_Type_dropdown_list1 = wait.until(
                EC.presence_of_element_located(element))
            print(Transcation_Type_dropdown_list1)

        for element1 in Transcation_Type_dropdown_list:
            element1.click()
            time.sleep(5)

    def taxability_dropdown(self):
        # check mandatory star
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        Taxabilty_in_Tax_history = wait.until(
            EC.presence_of_element_located(self.taxability_input_feild))
        Taxabilty_in_Tax_history.send_keys(Keys.TAB)
        error_message_in_Taxability = wait.until(
            EC.presence_of_element_located(self.error_message_in_transcation_type))

        if error_message_in_Taxability.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_in_Taxability).perform()

            # Capture the text of the error message
            error_message_text = error_message_in_Taxability.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "This field is required"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("validation message in Transcation Type is not displayed")

        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        Taxabilty_in_Tax_history_list = wait.until(
            EC.presence_of_element_located(self.taxability_input_feild))
        for element in Taxabilty_in_Tax_history_list.text:
            print(element)
            time.sleep(3)
        for element in Taxabilty_in_Tax_history_list.get_attribute("id"):
            element.click()
            time.sleep(3)

        self.check_reverse_charge_applicability = (By.ID, "taxRateItem80")
        self.reverse_charge_applicability_drop_down = (By.XPATH, '//ul[@id="taxRateItem80-listbox"]//li')
        self.Input_credit_eligibility = (By.ID, "taxRateItem90")
        self.check_Horizantal_scrolling_Right_Tax_history = (By.ID, "taxRateItem150")
        self.check_Horizantal_scrolling_Left_Tax_history = (By.ID, '"taxRateItem10"')
        self.click_close_Close_button_in_Tax_history = (By.ID, 'taxRateHistoryCloseButton')
        self.click_X_button_in_Tax_History = (By.XPATH, '(//i[@class="fa fa-times c-pointer"])[3]')
        self.close_button_for_gst = (By.XPATH, '(//i[@class="fa fa-times c-pointer"])[2]')

    def Reverse_charge_Applicability(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        Reverse_charge_applicability_element = wait.until(
            EC.presence_of_element_located(self.check_reverse_charge_applicability)).get_attribute("placeholder")
        if Reverse_charge_applicability_element is not None:
            print(f"The place holder is:,{Reverse_charge_applicability_element}")
        else:
            print("The place holder is not available")

        Reverse_charge_applicability_element1 = Reverse_charge_applicability_element.get_attribute("value")
        Expectedvalue = "Not Applicable"

        if Reverse_charge_applicability_element1 == Expectedvalue:
            print(f"The default value in dropdown is :,{Reverse_charge_applicability_element1}")
        else:
            print("The default value is not there as Not Applicable")

        # DROP DOWN LIST
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        Reverse_charge_applicability_drop_down_list = wait.until(
            EC.presence_of_element_located(self.reverse_charge_applicability_drop_down))
        print(len(Reverse_charge_applicability_drop_down_list))

        for element in Reverse_charge_applicability_drop_down_list:
            print(element.text)
            time.sleep(3)

        for element1 in Reverse_charge_applicability_drop_down_list:
            element1.click()
            time.sleep(5)

        # INPUT CREDIT ELIGIBITY PLACEHOLDER AND DROPDOWN
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        Input_credit_eligibility_element = wait.until(
            EC.presence_of_element_located(self.Input_credit_eligibility)).get_attribute("placeholder")
        if Input_credit_eligibility_element is not None:
            print(f"The placeholder in Input Credit Eligibility is:,{Input_credit_eligibility_element}")
        else:
            print("The place holder in Input credit eligibility is not available")
        if Input_credit_eligibility_element.is_enabled():
            print(f"{Input_credit_eligibility_element} ,is in enabled state ")
        else:
            print(f"{Input_credit_eligibility_element} ,is in disable state ")

        # HORIZANTAL SCROLLING BASED ON ELEMENT
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        Horizantal_scrolling_Tax_History_Right = wait.until(
            EC.presence_of_element_located(self.check_Horizantal_scrolling_Right_Tax_history))
        element_width = Horizantal_scrolling_Tax_History_Right.size['width']
        # Scroll the element into view using JavaScript
        self.driver.execute_script(f"arguments[0].scrollLeft -= {element_width};")
        # Adding a wait after scrolling to allow the content to load if needed
        time.sleep(5)

        # HORIZANTAL SCROLLING LEFT
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        Horizantal_scrolling_Tax_History_Left = wait.until(
            EC.presence_of_element_located(self.check_Horizantal_scrolling_Left_Tax_history))
        element_width1 = Horizantal_scrolling_Tax_History_Left.size['width']
        # Scroll the element into view using JavaScript
        self.driver.execute_script(f"arguments[0].scrollLeft += {element_width1};")
        # Adding a wait after scrolling to allow the content to load if needed
        time.sleep(5)

        # CHECK 2 CLOSE BUTTONS AT A TIME
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[TimeoutException, StaleElementReferenceException,
                                                 ElementClickInterceptedException])
        First_close_button_in_Tax_history = wait.until(
            EC.invisibility_of_element(self.click_close_Close_button_in_Tax_history)).click()
        if First_close_button_in_Tax_history.is_clicked():
            print(f"The button clicked successfully: {First_close_button_in_Tax_history}")

        # CHECK SECOND BUTTON ALSO
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        Second_button_X_in_Tax_History = wait.until(
            EC.presence_of_element_located(self.click_X_button_in_Tax_History))
        Second_button_X_in_Tax_History.click()
        time.sleep(5)

        # CLICK_CLOSE_OF_GST
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[TimeoutException, StaleElementReferenceException,
                                                 ElementClickInterceptedException])
        wait.until(EC.invisibility_of_element(self.close_button_for_gst)).click()

        # TDS CHECKING IN STAUTORY DETAILS
        self.click_on_TDS_in_statutory = (By.XPATH, 'StatutoryTdsDetailsButton')
        self.check_mandatory_star_in_Nature_of_payment_TDS_in_GST_in_Group = (By.XPATH, '//th[@width="40%"]')
        self.check_nature_of_payment_drop_down_in_TDS_in_GST_in_groups = (By.ID, 'tdsInput0')

    def click_on_TDS_in_statutory(self):
        return_under_group_drop = self.Click_on_statutory()
        get_attribute_value = return_under_group_drop.get_attribute("value")

        # Check the attribute value and proceed accordingly
        if get_attribute_value == "Loans & Advances (Asset)":
            print("loans and advances are selected in dropdown")
            # Wait for the statutory button and handle ElementClickInterceptedException
            wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                                 ignored_exceptions=[Exception, ElementClickInterceptedException])
            statutory_button = wait.until(
                EC.presence_of_element_located(self.click_on_statutory_locator))
            # Click on the statutory button
            statutory_button.click()

            print("statutory button clicked")
            switchingToPopUpWindow = self.driver.window_handles[-1]
            self.driver.switch_to.window(switchingToPopUpWindow)
            wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                                 ignored_exceptions=[Exception, ElementClickInterceptedException])

            statutory_details_inside_popup = wait.until(
                EC.presence_of_all_elements_located(self.click_on_TDS_in_statutory)
            )
            if statutory_details_inside_popup.is_enabled():
                statutory_details_inside_popup.click()
                time.sleep(5)

        switchingToPopUpWindow = self.driver.window_handles[-1]
        self.driver.switch_to.window(switchingToPopUpWindow)
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception, ElementClickInterceptedException])

        Nature_of_payment_mandatory_star = wait.until(
            EC.presence_of_all_elements_located(self.check_mandatory_star_in_Nature_of_payment_TDS_in_GST_in_Group))
        if '*' in Nature_of_payment_mandatory_star:
            print(f"MANDATORY STAR EXIXTS IN:,{Nature_of_payment_mandatory_star}")
        else:
            print("MANDATORY STAR DOES NOT EXISTS")
            # CHECK KEYBOARD NAVIGATION ON FIRST INPUT FEILD
        Nature_of_payment_keyboard_navigation_checking = wait.until(
            EC.presence_of_all_elements_located(self.check_mandatory_star_in_Nature_of_payment_TDS_in_GST_in_Group))
        if Nature_of_payment_keyboard_navigation_checking == self.driver.switch_to.active_element:
            print("Cursor is initially focused on the input box")
        else:
            print("Cursor is not focused on the input box")

            # pyenchant's library to check spelling mistakes
        import enchant

        Nature_of_payment_placeholder = Nature_of_payment_keyboard_navigation_checking.get_attribute("placeholder")
        english_dict = enchant.Dict("en_US")
        if Nature_of_payment_placeholder is not None:
            print(f"THE PLACEHOLDER IS: {Nature_of_payment_placeholder}")
            if english_dict.check(Nature_of_payment_placeholder):
                print("SPELLING IS CORRECT")
            else:
                print("SPELLING IS WRONG")
            if Nature_of_payment_placeholder.istitle():
                print("First letter started with a capital letter")
            else:
                print("First letter is not started with a capital letter")
        else:
            print("NATURE OF PLACEHOLDER DOES NOT EXIST")

        self.check_mandatory_star_in_Applicable_from = (By.NAME, "tdsDetails[0].applicableFrom")

    def Check_applicable_from_in_TDS(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception, ElementClickInterceptedException])
        Applicable_from_in_Tds = wait.until(
            EC.presence_of_all_elements_located(self.check_mandatory_star_in_Applicable_from)).get_attribute(
            "placeholder")
        if Applicable_from_in_Tds is not None:
            print(f"THE PLACEHOLDER VALUE IS:,{Applicable_from_in_Tds}")
        else:
            print("PLACEHOLDER DOES NOT EXISTS")

        default = Applicable_from_in_Tds.get_attribute("value")
        expected_error_message = "01/04/2020"  # Replace with your expected error message

        if default == expected_error_message:
            print(f"Validation error message matches the expected error message:, {default}")
        else:
            print(f"Validation error message does not match the expected error message. Actual:, {default}")
