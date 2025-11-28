import time
from datetime import datetime

from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common import NoSuchElementException, TimeoutException, StaleElementReferenceException, \
    ElementClickInterceptedException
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


class Create_sales_in_Voucher:
    def __init__(self, driver):

        (self.error_message_of_empty_value_voucher_date, self.Toast_message_for_voucher_date,
         self.customer_details_drop_down,
         self.check_entry_date_input_box, self.error_message_for_input_in_voucher_number,
         self.toast_message_input_feild,
         self.error_message_for_empty_string, self.enter_voucher_no,
         self.check_GST_toggle_button_is_default_in_enable_state, self.customer_details_drop_down1,
         self.check_tool_tip_in_customer_details, self.check_text_like_cr_dr_Amount_0_customer_details_box,
         self.Enter_More_details_button, self.Due_Date_input_box, self.check_place_of_supply_drop_down,
         self.check_place_of_supply_drop_down_list, self.click_on_close_button, self.click_X_button_to_close,
         self.click_on_preferences, self.click_on_general_preferences, self.check_check_boxes_list,
         self.Default_voucher_date, self.click_Default_voucher_date_dropdown, self.click_default_date_dropdown,
         self.check_voucher_date_dropdown_list, self.click_on_X_button,
         self.check_default_Billed_from_shipped_from_feilds_list) = [None] * 27

        self.driver = driver
        self.sign_in_page_Toast_message = (
            By.XPATH, '//div[normalize-space(text())="Welcome back! You have successfully signed in."]')
        self.click_on_select_organisation_drop_down = (
            By.XPATH, '(//span[@class="p-dropdown-trigger-icon p-clickable pi pi-chevron-down"])[1]')
        self.select_mahaveer_beauties_data_dropdown = (
            By.XPATH,
            '(//div[normalize-space(text())="MAHAVIR BEAUTY CENTER CR7"])[1]')
        self.click_on_create_button = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_on_Accounting_vouchers = (By.ID, "MODULE1")
        self.click_on_sales_button_in_Accounting_vouchers = (By.ID, "SUB_MODULE0")
        self.create_new_sales_name = (By.XPATH, '//input[@name="voucherTypeId"]')
        self.create_new_new_button = (
            By.XPATH, '//button[@class="btn btn-secondary btn-sm btn-block overflow-elipsis b-r-3"]')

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

    def Click_on_Accounting_vouchers(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])
        click_on_Accounting_vouchers = wait.until(
            EC.presence_of_element_located(self.click_on_Accounting_vouchers))
        click_on_Accounting_vouchers.click()

    def Click_on_sales_button_in_Accounting_vouchers(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])
        click_on_sales_button_locator_in_Accounting_vouchers = wait.until(
            EC.presence_of_element_located(self.click_on_sales_button_in_Accounting_vouchers))
        click_on_sales_button_locator_in_Accounting_vouchers.click()

    def Create_new_sales_name_locator(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])
        check_create_sales_button_to_create_new_voucher_type = wait.until(
            EC.presence_of_element_located(self.create_new_sales_name))
        check_create_sales_button_to_create_new_voucher_type.click()
        check_create_sales_button_to_create_new_voucher_type.send_keys()
        check_create_sales_button_to_create_new_voucher_type.send_keys(Keys.CONTROL + "a")
        check_create_sales_button_to_create_new_voucher_type.send_keys(Keys.DELETE)
        check_create_sales_button_to_create_new_voucher_type.send_keys("newsalesvouchertype")

    def click_create_voucher_type_new_button_for_new_voucher_type(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3,
                             ignored_exceptions=[Exception])

        check_create_voucher_type_sales_button_to_create_new_voucher_type = wait.until(
            EC.presence_of_element_located(self.create_new_sales_name))

        actions = ActionChains(self.driver)
        actions.move_to_element(check_create_voucher_type_sales_button_to_create_new_voucher_type).click().perform()
        time.sleep(3)
        check_create_voucher_type_sales_button_to_create_new_voucher_type.send_keys(Keys.ESCAPE)
        time.sleep(5)
        # GST TOGGLE BUTTON

        self.check_GST_toggle_button_is_default_in_enable_state = (By.XPATH, '//span[@class="p-inputswitch-slider"]')
        self.enter_voucher_no = (By.NAME, 'voucherNo')
        self.error_message_for_empty_string = (
            By.XPATH, '(//div[@class="error-div-parent"]//child::i[@aria-label="This field is madatory"])[1]')
        self.toast_message_input_feild = (By.XPATH, '//span[normalize-space(text())="Voucher Number"]')
        self.error_message_for_input_in_voucher_number = (By.XPATH, '//i[@aria-label="Characters not allowed"]')
        self.check_entry_date_input_box = (By.NAME, "entryDate")
        self.Toast_message_for_voucher_date = (By.XPATH, '//span[normalize-space(text())="Voucher Date"]')
        self.error_message_of_empty_value_voucher_date = (By.XPATH, '//i[@aria-label="Voucher date is required"]')
        self.customer_details_drop_down = (By.XPATH, '//ul[@id="VCHC4-listbox"]//li')

    def check_GST_Toggle_button(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])

        check_GST_Toggle_button_locator = wait.until(
            EC.presence_of_element_located(self.check_GST_toggle_button_is_default_in_enable_state))
        if check_GST_Toggle_button_locator.is_enabled():
            print("GST Toggle is default in enable state")
        else:
            print("GST Toggle is not in enable state")

    def check_voucher_default_value(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        check_voucher_no_defaulty_as_1 = wait.until(
            EC.presence_of_element_located(self.enter_voucher_no))
        actions = ActionChains(self.driver)
        actions.move_to_element(check_voucher_no_defaulty_as_1).perform()
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        check_voucher_input_feild_toast_message = wait.until(
            EC.presence_of_element_located(self.toast_message_input_feild))
        check_voucher_input_feild_toast_message1 = check_voucher_input_feild_toast_message.text
        print(check_voucher_input_feild_toast_message1)
        expected_message = "Voucher Number"
        if check_voucher_input_feild_toast_message1 == expected_message:
            print("both are equal")
        else:
            print("both are not equal")
        time.sleep(5)
        check_voucher_no_defaulty = check_voucher_no_defaulty_as_1.get_attribute("value")
        print(check_voucher_no_defaulty)
        excepted_value = "1"
        if check_voucher_no_defaulty == excepted_value:
            print(f"the default value is:,{check_voucher_no_defaulty}")
        else:
            print("default value is not 1")

        actions = ActionChains(self.driver)
        # Move the mouse to the specified coordinates
        actions.move_by_offset(100, 100).perform()
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_of_empty_value = wait.until(EC.presence_of_element_located(self.error_message_for_empty_string))
        if error_message_of_empty_value.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_of_empty_value).perform()

            # Capture the text of the error message
            error_message_text = error_message_of_empty_value.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "This field is madatory"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)

        else:
            print("error message is not dispalyed")

        return check_voucher_no_defaulty_as_1

    time.sleep(5)

    def error_message_for_wrong_value(self):
        check_voucher_default_value1 = self.check_voucher_default_value()
        check_voucher_default_value1.send_keys("@#########Dine")

        actions = ActionChains(self.driver)
        # Move the mouse to the specified coordinates
        actions.move_by_offset(100, 100).perform()

        wait = WebDriverWait(self.driver, 20, poll_frequency=3,
                             ignored_exceptions=[Exception])
        Error_message_of_wrong_input_in_voucher_no_feild = wait.until(
            EC.presence_of_element_located(self.error_message_for_input_in_voucher_number))

        if Error_message_of_wrong_input_in_voucher_no_feild.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(Error_message_of_wrong_input_in_voucher_no_feild).perform()

            # Capture the text of the error message
            error_message_text = Error_message_of_wrong_input_in_voucher_no_feild.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "Characters not allowed"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)

        else:
            print("error message is not dispalyed")

    def Toast_message_for_voucher_date(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        Toast_message_for_voucher_date = wait.until(EC.presence_of_element_located(self.Toast_message_for_voucher_date))
        Toast_message_for_voucher_date_text = Toast_message_for_voucher_date.text
        Expected_message = "Voucher Date"
        if Expected_message == Toast_message_for_voucher_date_text:
            print("both {Expected_message}={Toast_message_for_voucher_date_text} are equal")
        else:
            print("both {Expected_message}={Toast_message_for_voucher_date_text} are not equal")

    def check_entry_date_input_box(self):
        current_date = datetime.now().strftime('%d/%m/%Y')
        print(current_date)

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        Entry_date_input_feild = wait.until(EC.presence_of_element_located(self.check_entry_date_input_box))
        Entry_date = Entry_date_input_feild.get_attribute('value')
        if Entry_date == current_date:
            print(f"the date is same as:{Entry_date}={current_date}")
        else:
            print("the voucher date and current date are not same")
        return Entry_date_input_feild

    def empty_voucher_date_and_check_error_message(self):
        check_entry_date_input_box1 = self.check_entry_date_input_box()  # Corrected line
        check_entry_date_input_box1.send_keys(Keys.CONTROL + "a")
        check_entry_date_input_box1.send_keys(Keys.DELETE)
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_of_empty_value_in_voucher_date = wait.until(
            EC.presence_of_element_located(self.error_message_of_empty_value_voucher_date))
        if error_message_of_empty_value_in_voucher_date.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_of_empty_value_in_voucher_date).perform()

            # Capture the text of the error message
            error_message_text = error_message_of_empty_value_in_voucher_date.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "Enter a Valid Effective From Date"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)

        self.customer_details_drop_down1 = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[2]')
        self.check_text_like_cr_dr_Amount_0_customer_details_box = (
            By.XPATH, '(//p[@class="font-size-16 f-500 mb-0 text-primary"])[2]')

    def customer_details_drop_down(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])
        customer_details_drop_down = wait.until(
            EC.presence_of_element_located(self.customer_details_drop_down1))
        customer_details_drop_down.click()

        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])
        customer_details_drop_down_list = wait.until(
            EC.presence_of_element_located(self.customer_details_drop_down))
        print(len(customer_details_drop_down_list))
        for element in customer_details_drop_down_list:
            # Simulate the hover operation using JavaScript (instead of click)
            self.driver.execute_script("arguments[0].dispatchEvent(new Event('mouseover', {'bubbles': true}));",
                                       element)
            # Print information about the element as if it were clicked
            WebDriverWait(self.driver, 30).until(EC.visibility_of(element))
            print("Simulated click on element: ", element.text)
            self.driver.refresh()

    def check_dr_cr_text_in_customer_details_block(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])
        check_dr_cr_text_in_customer_details = wait.until(
            EC.presence_of_element_located(self.customer_details_drop_down1))
        check_dr_cr_text_in_customer_details1 = check_dr_cr_text_in_customer_details.text
        if check_dr_cr_text_in_customer_details1 == "0Dr":
            print(f"The Text contains:,{check_dr_cr_text_in_customer_details1}")
        else:
            print(f"The Text does not contains:,{check_dr_cr_text_in_customer_details1}")

        self.check_tool_tip_in_customer_details = (
            By.XPATH, '(//i[@class="fi fi-br-info font-size-12 text-primary"])[1]')

    def check_tool_tip_in_customer_details_block(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[Exception])
        check_tool_tip_in_customer_details = wait.until(
            EC.presence_of_element_located(self.check_tool_tip_in_customer_details))
        actions = ActionChains(self.driver)
        actions.move_to_element(check_tool_tip_in_customer_details).perform()
        check_tool_tip_in_customer_details1 = check_tool_tip_in_customer_details.text
        print(check_tool_tip_in_customer_details1)
        Excepted_data = "please compulsory select the dropdown data"
        if check_tool_tip_in_customer_details1 == Excepted_data:
            print(f"both:{Excepted_data}={check_tool_tip_in_customer_details1},are equal")
        else:
            print("both are not equal")

        self.Enter_More_details_button = (By.ID, "VCHC5")

    def click_Enter_More_Details_button_customer_details(self):
        wait = WebDriverWait(self.driver, timeout=15, poll_frequency=3, ignored_exceptions=[Exception])
        Enter_More_details = wait.until(EC.presence_of_element_located(self.Enter_More_details_button))
        Enter_More_details.click()

        switchingToCustomerDetailsPopUp = self.driver.window_handles[-1]
        self.driver.switch_to.window(switchingToCustomerDetailsPopUp)
        print('popup window handle:', switchingToCustomerDetailsPopUp)

        self.Due_Date_input_box = (By.ID, "CPID1")

    def Due_Date_input_box_inside_popup(self):
        wait = WebDriverWait(self.driver, timeout=15, poll_frequency=3, ignored_exceptions=[Exception])
        Due_Date_feild = wait.until(EC.presence_of_element_located(self.Due_Date_input_box))
        print(Due_Date_feild)
        if Due_Date_feild.is_enabled():
            print("Due Date feild is in enabled state")
        else:
            print("Due Date is in Disabled stae")

        self.check_place_of_supply_drop_down = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[5]')
        self.check_place_of_supply_drop_down_list = (By.XPATH, 'check_place_of_supply_drop_down')
        self.click_on_close_button = (By.ID, "CPIDCLOSE")
        self.click_X_button_to_close = (By.XPATH, '//i[@class="fa fa-times c-pointer"]')

    def click_on_place_of_supply_dropdown_in_Enter_More_details_in_customer_details(self):
        wait = WebDriverWait(self.driver, timeout=15, poll_frequency=3, ignored_exceptions=[Exception])
        click_place_of_supply_dropdown = wait.until(EC.presence_of_element_located(self.Due_Date_input_box))
        click_place_of_supply_dropdown.click()
        wait = WebDriverWait(self.driver, timeout=15, poll_frequency=3, ignored_exceptions=[Exception])
        click_place_of_supply_dropdown_list = wait.until(EC.presence_of_element_located(self.Due_Date_input_box))
        print(len(click_place_of_supply_dropdown_list))
        click_place_of_supply_dropdown_list1 = click_place_of_supply_dropdown_list.text
        for element1 in click_place_of_supply_dropdown_list1:
            # Simulate the hover operation using JavaScript (instead of click)
            self.driver.execute_script("arguments[0].dispatchEvent(new Event('mouseover', {'bubbles': true}));",
                                       element1)
            # Print information about the element as if it were clicked
            WebDriverWait(self.driver, 30).until(EC.visibility_of(element1))
            print("Simulated click on element: ", element1.text)

        # actions = ActionChains(self.driver)
        # actions.send_keys(Keys.ESCAPE).perform()
        self.driver.execute_script("arguments[0].dispatchEvent(new KeyboardEvent('keydown', {key: 'Escape'}));")

        self.driver.implicitly_wait(10)
        # SIMULATION OF CLOSE BUTTON
        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[Exception])
        Simulate_click_on_close_button = wait.until(EC.presence_of_element_located(self.click_on_close_button))
        self.driver.execute_script("arguments[0].click();", Simulate_click_on_close_button)
        # CLICK ON x BUTTON TO CLOSE
        wait = WebDriverWait(self.driver, timeout=15, poll_frequency=3, ignored_exceptions=[Exception])
        click_X_button_customer_details_popup = wait.until(EC.presence_of_element_located(self.click_X_button_to_close))
        click_X_button_customer_details_popup.click()

        self.click_on_preferences = (By.XPATH, '//span[normalize-space(text())="Preferences"]')
        self.click_on_general_preferences = (By.ID, 'CPPM1')
        self.check_check_boxes_list = (By.XPATH, '//div[@class="row form-mt-24"]//label')
        # CLICK ON PREFERENCES
        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_preferences = wait.until(EC.presence_of_element_located(self.click_on_preferences))
        click_on_preferences.click()

        switching_To_Preferences_popup = self.driver.window_handles[-1]
        self.driver.switch_to.window(switching_To_Preferences_popup)
        print('popup window handle:', switching_To_Preferences_popup)

        # CLICK ON GENERAL PREFERENCES
        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_general_preferences_inside_popup = wait.until(
            EC.presence_of_element_located(self.click_on_general_preferences))
        click_on_general_preferences_inside_popup.click()

        # CHECK CHECK-BOXES IN GENERAL PREFERENCES
        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_check_boxes_list = wait.until(EC.presence_of_element_located(self.check_check_boxes_list))
        for checkbox in click_on_check_boxes_list:
            checkbox_text = checkbox.text
            if checkbox.is_selected():
                print(f"Default state is selected - Text: {checkbox_text}")
                checkbox.click()
                time.sleep(3)
                checkbox.click()
            else:
                print(f"Default state is unchecked - Text: {checkbox_text}")
                checkbox.click()

        self.Default_voucher_date = (By.ID, "CPGP1")

    def default_voucher_date_dropdown_in_preferences(self):
        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[Exception])
        Default_voucher_date_locator = wait.until(EC.presence_of_element_located(self.check_check_boxes_list))
        Default_voucher_date_locator1 = Default_voucher_date_locator.get_attribute("value")
        print(Default_voucher_date_locator1)
        Expected_Message = "Date of Last Voucher"
        if Default_voucher_date_locator1 == Expected_Message:
            print(f"both {Default_voucher_date_locator1}={Expected_Message}")
        else:
            print("Both are not equal")

        self.click_Default_voucher_date_dropdown = (
            By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[5]')

        self.click_default_date_dropdown = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[5]')
        self.check_voucher_date_dropdown_list = (By.XPATH, '//ul[@id="CPGP1-listbox"]//li')

    def click_default_date_dropdown_element(self):
        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[Exception])
        Default_voucher_date_locator = wait.until(
            EC.presence_of_element_located(self.click_Default_voucher_date_dropdown))
        Default_voucher_date_locator.click()

        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[Exception])
        Default_voucher_date_list_locator = wait.until(
            EC.presence_of_element_located(self.check_voucher_date_dropdown_list))

        for element1 in Default_voucher_date_list_locator:
            # Simulate the hover operation using JavaScript (instead of click)
            self.driver.execute_script("arguments[0].dispatchEvent(new Event('mouseover', {'bubbles': true}));",
                                       element1)
            # Print information about the element as if it were clicked
            WebDriverWait(self.driver, 30).until(EC.visibility_of(element1))
            print("Simulated click on element: ", element1.text)

        self.driver.execute_script("arguments[0].dispatchEvent(new KeyboardEvent('keydown', {key: 'Escape'}));")

        self.click_on_close_button = (By.ID, 'CPGPCANCEL')
        self.click_on_X_button = (By.XPATH, '(//i[@class="fa fa-times c-pointer"])[2]')

    def click_on_close_and_X_button(self):
        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[Exception])
        Simulate_click_on_close_button = wait.until(EC.presence_of_element_located(self.click_on_close_button))
        self.driver.execute_script("arguments[0].click();", Simulate_click_on_close_button)

        # CLICK ON X BUTTON
        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_X_button = wait.until(EC.presence_of_element_located(self.click_on_X_button))
        click_on_X_button.click()

        self.check_default_Billed_from_shipped_from_feilds_list = (By.XPATH, '//div[@id="pr_id_210_content"]//i')

    def check_default_Billed_from_shipped_from_feilds_list_elements(self):
        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[Exception])
        check_default_Billed_from_shipped_from_feilds_list_elements = wait.until(
            EC.presence_of_element_located(self.click_on_X_button))
        print(len(check_default_Billed_from_shipped_from_feilds_list_elements))
        check_default_Billed_from_shipped_from_feilds_list_elements1 = check_default_Billed_from_shipped_from_feilds_list_elements.text
        for element in check_default_Billed_from_shipped_from_feilds_list_elements1:
            print(element)
            self.driver.implicitly_wait(10)

    
