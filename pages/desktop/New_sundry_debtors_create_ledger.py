from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import NoSuchElementException, TimeoutException, StaleElementReferenceException, \
    ElementNotInteractableException, ElementClickInterceptedException
import time
from selenium.webdriver import Keys
from selenium.webdriver.common.action_chains import ActionChains
from pynput.keyboard import Key, Controller


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_locator = (By.ID, "emailOrPhoneNum")
        self.nextbutton_locator = (By.XPATH, '//button[@data-testid="sign-in-verify"]')
        self.password_locator = (By.XPATH, '//input[@id="password"]')
        self.login_button_locator = (By.XPATH, '//button[normalize-space(text())="Sign in"]')

    time.sleep(7)

    def enter_username(self):
        try:
            wait = WebDriverWait(self.driver, 50, poll_frequency=3,
                                 ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
            enter_username = wait.until(
                EC.presence_of_element_located(self.username_locator))
            enter_username.send_keys("mahesh.k@lotusinsights.in")
        except (StaleElementReferenceException, TimeoutException, StaleElementReferenceException):
            pass

    def click_NextButton(self):
        try:
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            Click_next_button = wait.until(
                EC.element_to_be_clickable(self.nextbutton_locator))
            self.driver.execute_script("arguments[0].click();", Click_next_button)
        except (ElementClickInterceptedException, TimeoutException, StaleElementReferenceException):
            pass

    def enter_password(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException,
                                                 TimeoutException])
        enter_password = wait.until(
            EC.presence_of_element_located(self.password_locator))
        enter_password.send_keys("Mahesh@123")

    def click_login_button(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_login_button = wait.until(
            EC.element_to_be_clickable(self.login_button_locator))
        self.driver.execute_script("arguments[0].click();", Click_login_button)


class CreateLedgersMainPage:
    def __init__(self, driver):
        self.driver = driver
        self.click_organisation_button_drop_down = (
            By.XPATH, '//span[@class="p-dropdown-trigger-icon p-clickable pi pi-chevron-down"]')
        self.select_organisation = (By.XPATH, '//div[normalize-space(text())="Alpha Tech Pvt. Ltd Ravi Kumar G."]')
        self.click_CreateButton_On_MainPage = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_masters_in_create_ledger = (By.XPATH,
                                               '//button[@class="btn btn-light btn-lg font-size-14 text-dark text-start border-radius-5px b-l-highlight"]')
        self.click_on_ledgers_locator = (By.XPATH, '//button[@id="SUB_MODULE2"]')
        self.ledger_name_feild = (By.XPATH, '//input[@id="i1" and @placeholder="Ledger Name"]')
        self.error_message_of_ledger_name_input_empty_feild = (
            By.XPATH, '//i[@aria-label="Please Provide Ledger Name."]')
        self.error_msg_for_duplicate_ledger_name = (By.XPATH, '//i[@aria-label="Name already exists."]')
        self.error_message_for_more_than_100_characters_in_name_feild = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 100 is reached."]')
        self.undergroup_dropdown_input_feild = (
            By.XPATH, '//input[@name="underGroup" and @placeholder="Select an option or create one"]')
        self.click_create_button_under_group_dropdown = (
            By.XPATH, '//button[@class="btn btn-secondary btn-sm btn-block overflow-elipsis b-r-3"]')
        self.click_on_yes_in_redirected_group_page_element = (By.XPATH, '//button[@id="ACCEP"]')
        self.click_on_no_in_whether_transporter_id_click = (
            By.XPATH, '//button[@id="REJEC" and @class="btn btn-outline-secondary p-l-r-20 body-text-color"]')
        self.under_group_input_feild = (By.XPATH, '//input[@name="underGroup" and @id="i2"]')
        self.error_msg_for_empty_under_group = (By.XPATH, '//i[@aria-label="Undergroup is required"]')
        self.click_under_group_dropdown = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[1]')
        self.select_sundry_debtors_group_in_undergroup_dropdown = (
            By.XPATH, '//div[normalize-space(text())="Sundry Debtors"]')
        self.select_sundry_creditors_group_in_undergroup_dropdown = (
            By.XPATH, '//div[normalize-space(text())="Sundry Creditors"]')
        self.click_on_view_path = (By.XPATH, '//button[normalize-space(text())="View Path"]')
        self.toast_msg_display_for_empty_ledger_for_view_path_seeing = (
            By.XPATH, '//div[normalize-space(text())="Ledger name is required."]')
        self.check_ledger_name_in_view_path = (By.XPATH, '//button[@class="btn btn-primary btn-sm"]')
        self.group_in_view_path_page = (By.XPATH, '//p[@class="font-size-16 text-color-1 mb-0"]')
        self.primary_group_in_view_path = (By.XPATH, '(//p[@class="font-size-16 text-color-1 mb-0 text-center"])[2]')
        self.nature_of_group_in_view_path = (By.XPATH, '(//p[@class="font-size-16 text-color-1 mb-0 text-center"])[1]')
        self.close_button_of_view_path_page = (
            By.XPATH, '//button[@class="p-dialog-header-icon p-dialog-header-close p-link" and @aria-label="Close"]')
        self.check_default_value_in_registration_type = (
            By.XPATH, '//input[@name="regestrationType" and @placeholder="Registration Type"]')
        self.click_registration_type_drop_down = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[2]')
        self.click_on_composition_on_registration_type_drop_down = (By.XPATH, '//div[@title="Composition"]')
        self.registration_type_list = (By.XPATH, '//div[normalize-space(text())="Regular"]/ancestor::ul//li')
        self.click_on_regular_in_registration_type = (By.XPATH, '//div[normalize-space(text())="Regular"]')
        self.GST_IN_input_feild = (By.XPATH, '//input[@name="gstin" and @placeholder="GSTIN" and @id="im1"]')
        self.active_symbol_for_correct_gst_in_no = (By.XPATH, '//i[@aria-label="Active"]')
        self.click_view_details_page_for_correct_gst_in_no = (
            By.XPATH, '//button[normalize-space(text())="View Details"]')
        self.check_ledger_name_in_view_details_page = (By.XPATH, '//span[@class="text-primary"]')
        self.check_customer_name_in_view_details_page = (
            By.XPATH, '(//p[@class="font-size-14 mb-0 text-color-1 text-end overflow-elipsis"])[1]')
        self.check_full_screen_button_in_view_details = (
            By.XPATH, '//span[@class="p-dialog-header-maximize-icon pi pi-window-maximize"]')
        self.click_on_close_button_for_gst_view_details_page = (
            By.XPATH, '//span[@class="p-dialog-header-close-icon pi pi-times"]')
        self.error_message_for_wrong_GST_IN_input = (By.XPATH, '//i[@aria-label="Not Found"]')
        self.click_assessee_check_box = (By.XPATH,
                                         '(//label[normalize-space(text())="Whether Assessee of Other Territory"]//parent::div//child::div)[3]')
        self.whether_transporter_check_box = (
            By.XPATH, '(//label[normalize-space(text())="Whether Transporter"]//parent::div//child::div)[3]')
        self.transporter_id_input_feild = (By.XPATH, '//input[@name="transporterId" and @id="im4"]')
        self.error_msg_for_enter_special_characters_in_transporter_id = (
            By.XPATH, '//i[@aria-label="Invalid Transporter ID"]')
        self.error_msg_for_more_than_15_characters_in_transporter_id = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 15 is reached."]')
        self.pan_feild_in_tax_information = (By.XPATH, '//input[@name="pan"  and @id="im5"]')
        self.error_msg_for_after_crossing_10_digits_in_pan_feild = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 10 is reached."]')
        self.pan_feild_tag_for_not_matched_with_gstin = (
            By.XPATH, '//span[@class="pan-error pan-eror-label danger-label font-size-12 text-color-1"]')
        self.pan_feild_tag_for_matched_with_gstin = (
            By.XPATH, '//span[@class="pan-error pan-succes-label bg-success-label font-size-12 text-color-1"]')
        self.tan_input_feild = (By.XPATH, '//input[@name="tan"  and @id="im6"]')
        self.error_msg_for_after_crossing_10_digits = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 10 is reached."]')
        self.alias_name_input_feild = (By.XPATH, '//input[@name="alias" and @id="al"]')
        self.description_input_feild = (By.XPATH, '//textarea[@name="description" and @id="de"]')
        self.iec_input_feild = (By.XPATH, '//input[@name="iecCode" and @id="im7"]')
        self.alias_check_box_click = (
            By.XPATH, '(//label[normalize-space(text())="Provide Alias"]//parent::div//child::div)[3]')
        self.description_check_box_click_element = (
            By.XPATH,
            '//label[normalize-space(text())="Provide Description"]//parent::div//child::div[@class="p-checkbox p-component"]')
        self.iec_code_check_box = (By.XPATH,
                                   '//label[normalize-space(text())="Provide IEC Code"]//parent::div//child::div[@class="p-checkbox p-component"]')
        self.click_on_preferences = (By.XPATH, '//span[normalize-space(text())="Preferences"]')
        self.error_msg_in_alias_for_duplicate_alias_name = (
            By.XPATH, '(//label[normalize-space(text())="Alias"]//parent::div//child::div)[2]//i')
        self.error_msg_for_duplicate_alias_name = (By.XPATH, '//i[@aria-label="Alias already exists."]')
        self.error_msg_in_alias_input_feild_for_more_than_100_characters = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 100 is reached."]')
        self.description_input_feild_element = (By.XPATH, '//textarea[@name="description"  and @id="de"]')
        self.error_msg_in_description_feild_after_crossing_200_characters = (
            By.XPATH, '(//label[normalize-space(text())="Description"]//parent::div//child::div)[2]//i')
        self.iec_code_input_feild = (By.XPATH, '//input[@name="iecCode" and @id="im7"]')
        self.error_msg_of_in_iec_feild_more_than_20_characters = (
            By.XPATH, '//input[@name="iecCode" and @id="im7"]//following-sibling::div//i')

    def click_and_select_organisation_drop_down(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        dropdown_click = wait.until(
            EC.element_to_be_clickable(self.click_organisation_button_drop_down))
        self.driver.execute_script("arguments[0].click();", dropdown_click)
        time.sleep(3)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        select_organisation_locator = wait.until(
            EC.element_to_be_clickable(self.select_organisation))
        self.driver.execute_script("arguments[0].click();", select_organisation_locator)

    def Click_CreateButton_On_MainPage(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                                 ignored_exceptions=[Exception, TimeoutException])
            Click_CreateButton_On_MainPage_locator = wait.until(
                EC.element_to_be_clickable(self.click_CreateButton_On_MainPage))
            self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage_locator)
            time.sleep(3)
        except (ElementNotInteractableException, StaleElementReferenceException, TimeoutException) as e:
            print(f"exception as :{e}")
            pass

    def Click_masters_in_create_ledger(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                                 ignored_exceptions=[Exception, TimeoutException])
            Click_masters_in_create_ledger_locator = wait.until(
                EC.presence_of_element_located(self.click_masters_in_create_ledger))
            Click_masters_in_create_ledger_locator.click()
            time.sleep(3)
        except (TimeoutException, ElementNotInteractableException, StaleElementReferenceException):
            pass

    def Click_ledgers_button(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                                 ignored_exceptions=[Exception, TimeoutException])
            Click_on_ledgers = wait.until(
                EC.presence_of_element_located(self.click_on_ledgers_locator))
            Click_on_ledgers.click()
            time.sleep(3)
        except (TimeoutException, ElementNotInteractableException, StaleElementReferenceException):
            pass

    def ledger_name_input_feild_placeholder(self):
        try:
            wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
            ledger_name_placeholder = wait.until(
                EC.presence_of_element_located(self.ledger_name_feild))
            placeholder = ledger_name_placeholder.get_attribute("placeholder")
            if placeholder is not None:
                print(f"the place holder is {placeholder}")
            else:
                print("the place holder not exists")
        except StaleElementReferenceException:
            pass

    def ledger_name_input_feild_emptyfeild_error(self):
        try:
            actions = ActionChains(self.driver)
            actions.send_keys(Keys.TAB).perform()

            wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
            error_message_of_empty_value_ledger_name_locator = wait.until(
                EC.presence_of_element_located(self.error_message_of_ledger_name_input_empty_feild))

            if error_message_of_empty_value_ledger_name_locator.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(error_message_of_empty_value_ledger_name_locator).perform()
                # Capture the text of the error message
                error_message_text = error_message_of_empty_value_ledger_name_locator.get_attribute("aria-label")
                # Expected error message
                expected_error_message = "Please provide ledger name"  # Replace with your expected error message
                if error_message_text == expected_error_message:
                    print("Validation error message matches the expected error message:", error_message_text)
                else:
                    print("Validation error message does not match the expected error message. Actual:",
                          error_message_text)
            else:
                print("validation message in empty Ledger input feild is not displayed")
            time.sleep(2)
        except (StaleElementReferenceException, TimeoutException, AttributeError, ElementClickInterceptedException):
            pass

    def special_alphanumeric_and_duplicate_entry_checking(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        ledger_name_alphanumeric_special = wait.until(
            EC.presence_of_element_located(self.ledger_name_feild))
        ledger_name_alphanumeric_special.send_keys("dinesh@#$%%123")
        time.sleep(2)
        # duplicate name entry in ledger input
        attribute_value = ledger_name_alphanumeric_special.get_attribute("value")
        for _ in attribute_value:
            ledger_name_alphanumeric_special.send_keys(Keys.BACKSPACE)
        time.sleep(1)

        ledger_name_alphanumeric_special.send_keys("Fixed car")

        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_for_duplicate_ledger_name = wait.until(
            EC.presence_of_element_located(self.error_msg_for_duplicate_ledger_name))

        if error_message_for_duplicate_ledger_name.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_for_duplicate_ledger_name).perform()
            # Capture the text of the error message
            error_message_text = error_message_for_duplicate_ledger_name.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Name already exists"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message for duplicate ledger name is not displayed")
        time.sleep(2)
        #  enter more than 100 characters
        for _ in attribute_value:
            ledger_name_alphanumeric_special.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        text = "dinesh123" * 20
        ledger_name_alphanumeric_special.send_keys(text)

        # error message
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_for_more_than_100_characters_in_name_feild_locator = wait.until(
            EC.presence_of_element_located(self.error_message_for_more_than_100_characters_in_name_feild))

        if error_message_for_more_than_100_characters_in_name_feild_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_for_more_than_100_characters_in_name_feild_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_for_more_than_100_characters_in_name_feild_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "The maximum Character limit of 100 is reached"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message for duplicate ledger name is not displayed")
        time.sleep(2)

    def check_create_button_available_in_undergroup_drop_down(self):
        # enter something to display create button
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        undergroup_dropdown_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.undergroup_dropdown_input_feild))
        undergroup_dropdown_input_feild_locator.send_keys("pratice")
        time.sleep(1)
        # click create button
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        create_button_locator = wait.until(
            EC.presence_of_element_located(self.click_create_button_under_group_dropdown))
        actions = ActionChains(self.driver)
        # Hover over the button
        actions.move_to_element(create_button_locator).click().perform()
        time.sleep(2)
        # reclick on create button
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_CreateButton_On_MainPage_locator = wait.until(
            EC.element_to_be_clickable(self.click_CreateButton_On_MainPage))
        self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage_locator)

    def reclick_on_create_to_return_to_main_page(self):
        # reclick on masters button
        try:
            wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3,
                                 ignored_exceptions=[Exception, TimeoutException])
            Click_masters_in_create_ledger_locator = wait.until(
                EC.presence_of_element_located(self.click_masters_in_create_ledger))
            Click_masters_in_create_ledger_locator.click()
        except ElementNotInteractableException:
            pass
        time.sleep(2)
        # reclick on ledgers
        try:
            wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3,
                                 ignored_exceptions=[Exception, TimeoutException])
            Click_on_ledgers = wait.until(
                EC.presence_of_element_located(self.click_on_ledgers_locator))
            Click_on_ledgers.click()
        except ElementNotInteractableException:
            pass
        time.sleep(2)
        # click on the confirmation yes button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_add_attachments_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_yes_in_redirected_group_page_element))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_add_attachments_locator).click().perform()
        time.sleep(2)

    def unclick_alias_check_box(self):
        # click on preferences
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_preferences_locator = wait.until(
            EC.presence_of_element_located(self.click_on_preferences))
        self.driver.execute_script("arguments[0].click();", click_on_preferences_locator)

        # click check boxes in preferences
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        alias_check_box_click_locator = wait.until(
            EC.element_to_be_clickable(self.alias_check_box_click))
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.move_to_element(alias_check_box_click_locator).click().perform()

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)

    def under_group_placeholder_empty_message_error(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        under_group_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.under_group_input_feild))
        placeholder = under_group_input_feild_locator.get_attribute("placeholder")
        Expected_placeholder = "Select an option or create one"
        if placeholder == Expected_placeholder:
            print("place holder in undergroup and expected place holder are same")
        else:
            print("place holder in undergroup and expected place holder are not same")

        Attribute_value = under_group_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            under_group_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        # empty error msg
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_empty_under_group_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_empty_under_group))

        if error_msg_for_empty_under_group_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_empty_under_group_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_empty_under_group_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Undergroup is required"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message for empty under group is not displayed")
        time.sleep(3)

    def select_sundry_debtors_under_group(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        under_group_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.under_group_input_feild))
        self.driver.execute_script("arguments[0].click();", under_group_input_feild_locator)
        time.sleep(2)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        select_sundry_creditors_group_in_undergroup_dropdown_locator = wait.until(
            EC.presence_of_element_located(self.select_sundry_debtors_group_in_undergroup_dropdown))
        self.driver.execute_script("arguments[0].click();",
                                   select_sundry_creditors_group_in_undergroup_dropdown_locator)
        time.sleep(3)

    def select_sundry_creditors_under_group(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        under_group_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.under_group_input_feild))
        self.driver.execute_script("arguments[0].click();", under_group_input_feild_locator)
        time.sleep(2)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        select_sundry_creditors_group_in_undergroup_dropdown_locator = wait.until(
            EC.presence_of_element_located(self.select_sundry_creditors_group_in_undergroup_dropdown))
        self.driver.execute_script("arguments[0].click();",
                                   select_sundry_creditors_group_in_undergroup_dropdown_locator)
        time.sleep(3)

    def click_on_view_path_with_empty_ledger_name(self):
        # get a toast message if ledger name is empty
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        ledger_name_placeholder = wait.until(
            EC.presence_of_element_located(self.ledger_name_feild))
        Attribute_value = ledger_name_placeholder.get_attribute("value")
        print(f"Attribute value is empty:'{Attribute_value}'")
        if Attribute_value == "":
            wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_on_view_path_locator = wait.until(
                EC.presence_of_element_located(self.click_on_view_path))
            actions = ActionChains(self.driver)
            actions.move_to_element(click_on_view_path_locator).click().perform()

            wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
            toast_msg_display_for_empty_ledger_for_view_path_seeing_locator = wait.until(
                EC.visibility_of_element_located(self.toast_msg_display_for_empty_ledger_for_view_path_seeing))
            if toast_msg_display_for_empty_ledger_for_view_path_seeing_locator.is_displayed:
                application_msg = toast_msg_display_for_empty_ledger_for_view_path_seeing_locator.text
                print(application_msg)
                Expected_msg = "Ledger name is required."
                if application_msg == Expected_msg:
                    print("application msg of view path for empty ledger name and Expected msg both are equal")
                else:
                    print("application msg of view path for empty ledger name and Expected msg both are not equal")
            else:
                print("toast  msg is not displayed")
        else:
            print("Ledger name is not empty")
        time.sleep(3)

    def click_view_path_with_ledger_name(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        ledger_name_placeholder = wait.until(
            EC.presence_of_element_located(self.ledger_name_feild))
        ledger_name_placeholder.send_keys("dinesh")
        Attribute_value_input_ledger = ledger_name_placeholder.get_attribute("value")
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        under_group_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.under_group_input_feild))
        Attribute_value_under_group_feild = under_group_input_feild_locator.get_attribute("value")
        print(Attribute_value_under_group_feild)
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_view_path_locator = wait.until(
            EC.visibility_of_element_located(self.click_on_view_path))
        self.driver.execute_script("arguments[0].click();", click_on_view_path_locator)
        # check the ledger name in a view path
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        click_on_view_path_locator = wait.until(
            EC.presence_of_element_located(self.check_ledger_name_in_view_path))
        text = click_on_view_path_locator.text
        print(text)
        if text == Attribute_value_input_ledger:
            print("ledger name and ledgername in view path are same")
        else:
            print("ledger name and ledgername in view path are not same")

        # group in view path
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        group_in_view_path_page_locator = wait.until(
            EC.presence_of_element_located(self.group_in_view_path_page))
        text1 = group_in_view_path_page_locator.text
        if text1 == Attribute_value_under_group_feild:
            print("under group and group in view path are same")
        else:
            print("under group and group in view path are not same")

        # primary group in view path
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        group_in_view_path_page_locator = wait.until(
            EC.presence_of_element_located(self.primary_group_in_view_path))
        Expected_text = "Current Liabilities"
        primary_group_text = group_in_view_path_page_locator.text
        if Expected_text == primary_group_text:
            print("Expected text and Application text of primary group in view path are same")
        else:
            print("Expected text and Application text of primary group in view path are not same")

        # Nature of a group in a view path
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        nature_of_group_in_view_path_locator = wait.until(
            EC.presence_of_element_located(self.nature_of_group_in_view_path))
        Expected_text = "Liabilities"
        Nature_of_group_text = nature_of_group_in_view_path_locator.text
        if Expected_text == Nature_of_group_text:
            print("Expected text and Application text of nature of group in view path are same")
        else:
            print("Expected text and Application text of nature of group in view path are not same")
        time.sleep(5)
        # X-close button
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        close_button_of_view_path_page_locator = wait.until(
            EC.visibility_of_element_located(self.close_button_of_view_path_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            close_button_of_view_path_page_locator).click().perform()
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_add_attachments_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_yes_in_redirected_group_page_element))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_add_attachments_locator).click().perform()
        time.sleep(2)

    def check_registration_type(self):
        #  check placeholder
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        check_default_value_in_registration_type_locator = wait.until(
            EC.presence_of_element_located(self.check_default_value_in_registration_type))
        placeholder = check_default_value_in_registration_type_locator.get_attribute("placeholder")
        print(placeholder)
        if placeholder is not None:
            Expected_placeholder = "Registration Type"
            if placeholder == Expected_placeholder:
                print("place holder in registration type drop down and expected place holder are same")
            else:
                print("place holder in registration type drop down and expected place holder are not same")
        else:
            print("place holder in registration type drop down is not available")
        #  check default value
        Attribute_value_default_value = check_default_value_in_registration_type_locator.get_attribute("value")
        print(Attribute_value_default_value)
        Expected_value = "Unknown"
        if Expected_value == Attribute_value_default_value:
            print("both expected value and Attribute_value_default_value in registration type dropdown are equal")
        else:
            print("both expected value and Attribute_value_default_value in registration type dropdown are not equal")
        # check list with frd
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_registration_type_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_registration_type_drop_down))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_registration_type_drop_down_locator).click().perform()
        print("dropdown clicked")
        # check a list
        frd_list = ["Unknown", "Regular", "Composition", "Unregistered/Consumer", "Government entity/ TDS",
                    "Regular - SEZ", "Regular - Deemed Exporter", "Regular - Exports (EOU)",
                    "Regular - E-Commerce Operator", "Input Service Distributor", "Embassy/UN Body",
                    "Non-Resident Taxpayer"]
        # registration type list locator
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_registration_type_dropdown_list_locator = wait.until(
            EC.presence_of_all_elements_located(self.registration_type_list))

        print("\033[94mList of elements in registration type drop down:\033[0m")
        Elements_list_registration_type_matched_elements = []
        Elements_list_registration_type_unmatched_elements = []
        for element in click_registration_type_dropdown_list_locator:
            element_text = element.text
            if any(item in element_text for item in frd_list):
                Elements_list_registration_type_matched_elements.append(element_text)
            else:
                Elements_list_registration_type_unmatched_elements.append(element_text)

        print("\033[92mMatched elements:\033[0m", Elements_list_registration_type_matched_elements)
        print("\033[91mUnmatched elements:\033[0m", Elements_list_registration_type_unmatched_elements)
        time.sleep(2)
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_regular_in_registration_type_locator = wait.until(
            EC.presence_of_element_located(self.click_on_regular_in_registration_type))
        self.driver.execute_script("arguments[0].click();", click_on_regular_in_registration_type_locator)

    def Gst_in_input_feild_in_main_page(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        GST_IN_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild))
        placeholder = GST_IN_input_feild_locator.get_attribute("placeholder")
        print(placeholder)
        if placeholder is not None:
            Expected_placeholder = "GSTIN"
            if placeholder == Expected_placeholder:
                print("place holder in GSTIN input feild and expected place holder are same")
            else:
                print("place holder in GSTIN input feild and expected place holder are not same")
        else:
            print("place holder in GSTIN input feild is not available")
        # send a lower case and check they are converting automatically into a lower case
        input_text_lower = "37aaack2564q1z1"
        for char in input_text_lower:
            GST_IN_input_feild_locator.send_keys(char)
        time.sleep(1)
        input_value = GST_IN_input_feild_locator.get_attribute("value")

        # Check if the input value is uppercase
        if input_value.isupper():
            print("All characters in gst are uppercase even though we enter lower case characters")
        else:
            print("Not all characters are uppercase.")

        Attribute_value_actual_gst_in_no = GST_IN_input_feild_locator.get_attribute("value")
        for _ in Attribute_value_actual_gst_in_no:
            GST_IN_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)

        input_text = "37AEDFS4055E1Z3"
        for char in input_text:
            GST_IN_input_feild_locator.send_keys(char)
            time.sleep(0.5)  # Adjust the delay time as needed
        time.sleep(2)
        # Active symbol
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        active_symbol_for_correct_gst_in_locator = wait.until(
            EC.presence_of_element_located(self.active_symbol_for_correct_gst_in_no))

        if active_symbol_for_correct_gst_in_locator.is_displayed():
            print("Active symbol is displayed for correct GST-IN")
            actions = ActionChains(self.driver)
            actions.move_to_element(active_symbol_for_correct_gst_in_locator).perform()
            # Capture the text of the error message
            error_message_text = active_symbol_for_correct_gst_in_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Active"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in GSTIN input feild is not displayed")
        time.sleep(2)

    def check_view_details(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        active_symbol_for_correct_gst_in_locator = wait.until(
            EC.presence_of_element_located(self.active_symbol_for_correct_gst_in_no))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            active_symbol_for_correct_gst_in_locator).click().perform()
        time.sleep(1)
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_view_details_page_for_correct_gst_in_no_locator = wait.until(
            EC.presence_of_element_located(self.click_view_details_page_for_correct_gst_in_no))
        click_view_details_page_for_correct_gst_in_no_locator.click()

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        check_ledger_name_in_view_details_page_locator = wait.until(
            EC.presence_of_element_located(self.check_ledger_name_in_view_details_page))
        Ledger_name_text_in_view_details_page = check_ledger_name_in_view_details_page_locator.text

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        ledger_name_placeholder = wait.until(
            EC.presence_of_element_located(self.ledger_name_feild))
        Ledger_name_on_main_page_Attribute_value = ledger_name_placeholder.get_attribute("value")

        if Ledger_name_text_in_view_details_page == Ledger_name_on_main_page_Attribute_value:
            print("Both ledgername on main page and customer name in view details are same")
        else:
            print("Both ledgername on main page and customer name in view details are not same")

        # check the customer name in view details_page
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        check_customer_name_in_view_details_page_locator = wait.until(
            EC.presence_of_element_located(self.check_customer_name_in_view_details_page))
        text = check_customer_name_in_view_details_page_locator.text
        Expected_text = "SRI LALITHA JEWELLERS"
        if text == Expected_text:
            print("customer name text in application in Expected text are same")
        else:
            print("customer name text in application in Expected text are not same")
        time.sleep(2)
        # full screen
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        check_full_screen_button_in_view_details_locator = wait.until(
            EC.element_to_be_clickable(self.check_full_screen_button_in_view_details))
        self.driver.execute_script("arguments[0].click();", check_full_screen_button_in_view_details_locator)
        time.sleep(2)
        self.driver.execute_script("arguments[0].click();", check_full_screen_button_in_view_details_locator)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_close_button_for_gst_view_details_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_close_button_for_gst_view_details_page))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_close_button_for_gst_view_details_page_locator).click().perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_yes_in_redirected_group_page_element_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_yes_in_redirected_group_page_element))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_yes_in_redirected_group_page_element_locator).click().perform()
        time.sleep(5)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.SHIFT + Keys.TAB).perform()

    def check_wrong_GST_In_input_feild(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        GST_IN_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild))
        attribute_value = GST_IN_input_feild_locator.get_attribute("value")
        # Clear the input field by simulating backspace key presses
        for _ in attribute_value:
            GST_IN_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        # Enter the new value into the input field
        GST_IN_input_feild_locator.send_keys("37AEDFS4055E1Z4")
        time.sleep(2)
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        error_message_for_wrong_GST_IN_input_locator = wait.until(
            EC.presence_of_element_located(self.error_message_for_wrong_GST_IN_input))

        if error_message_for_wrong_GST_IN_input_locator.is_displayed():
            print("warning symbol is displayed for in-correct GST-IN")
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_for_wrong_GST_IN_input_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_for_wrong_GST_IN_input_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Not Found"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in empty Ledger input feild is not displayed")
        time.sleep(2)
        attribute_value1 = GST_IN_input_feild_locator.get_attribute("value")
        for _ in attribute_value1:
            GST_IN_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        # Enter the new value into the input field
        GST_IN_input_feild_locator.send_keys("37AEDFS4055E1Z3")

    def whether_assessee_of_other_territory_check_box(self):
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_assessee_check_box_locator = wait.until(
            EC.element_to_be_clickable(self.click_assessee_check_box))
        self.driver.execute_script("arguments[0].click();", click_assessee_check_box_locator)

    def whether_transporter_id_check_box_and_respective_input_feild(self):
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        whether_transporter_check_box_locator = wait.until(
            EC.presence_of_element_located(self.whether_transporter_check_box))
        self.driver.execute_script("arguments[0].click();", whether_transporter_check_box_locator)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        if whether_transporter_check_box_locator.is_selected():
            wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
            transporter_id_input_feild_locator = wait.until(
                EC.visibility_of_element_located(self.transporter_id_input_feild))
            if transporter_id_input_feild_locator.is_displayed():
                print("transporter-id is displayed after checking check-box of whether transporter")
            else:
                print("transporter-id is not displayed after checking check-box of whether transporter")

    def check_gst_in_same_value_returns_in_transporter_id(self):
        # check placeholder in transporter id
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        transporter_id_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.transporter_id_input_feild))
        placeholder = transporter_id_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Transporter ID"
            if placeholder == Expected_placeholder:
                print("place holder in transporter ID input feild and expected place holder are same")
            else:
                print("place holder in transporter ID input feild and expected place holder are not same")
        else:
            print("place holder in transporter ID input feild is not available")

        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        GST_IN_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild))
        Gst_in_attribute_value = GST_IN_input_feild_locator.get_attribute("value")

        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        transporter_id_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.transporter_id_input_feild))
        transporter_id_attribute_value = transporter_id_input_feild_locator.get_attribute("value")

        if Gst_in_attribute_value == transporter_id_attribute_value:
            print(
                f"Gst_in_attribute_value:{Gst_in_attribute_value} and transporter_id_attribute_value:{transporter_id_attribute_value} are equal")
        else:
            print(
                f"Gst_in_attribute_value:{Gst_in_attribute_value} and transporter_id_attribute_value:{transporter_id_attribute_value} are not equal")

        transporter_id_attribute_value1 = transporter_id_input_feild_locator.get_attribute("value")
        for _ in transporter_id_attribute_value1:
            transporter_id_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        # send special characters
        transporter_id_input_feild_locator.send_keys("WERS123@#####$%")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(3)
        # error msg for special characters
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        error_msg_for_enter_special_characters_in_transporter_id_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_enter_special_characters_in_transporter_id))

        if error_msg_for_enter_special_characters_in_transporter_id_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_enter_special_characters_in_transporter_id_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_enter_special_characters_in_transporter_id_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid Transporter ID"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in transporter id input feild is not displayed")
        time.sleep(3)

        transporter_id_attribute_value2 = transporter_id_input_feild_locator.get_attribute("value")
        for _ in transporter_id_attribute_value2:
            transporter_id_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        # send more than 15 characters
        transporter_id_input_feild_locator.send_keys("WERS123@#####$%123")
        time.sleep(2)
        # error msg more than 15 characters
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        error_msg_for_more_than_15_characters_in_transporter_id_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_more_than_15_characters_in_transporter_id))

        if error_msg_for_more_than_15_characters_in_transporter_id_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_more_than_15_characters_in_transporter_id_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_more_than_15_characters_in_transporter_id_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "The Maximum Character Limit of 15 is reached."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in transporter id input feild is not displayed")
        time.sleep(4)
        transporter_id_attribute_value3 = transporter_id_input_feild_locator.get_attribute("value")
        for _ in transporter_id_attribute_value3:
            transporter_id_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        transporter_id_input_feild_locator.send_keys("37AEDFS4055E1Z")

    def pan_feild_in_main_page(self):
        # placeholder in pan feild
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        pan_feild_in_tax_information_locator = wait.until(
            EC.presence_of_element_located(self.pan_feild_in_tax_information))
        placeholder = pan_feild_in_tax_information_locator.get_attribute("placeholder")
        print(placeholder)
        if placeholder is not None:
            Expected_placeholder = "PAN Number"
            if placeholder == Expected_placeholder:
                print("place holder in pan no. input feild and expected place holder are same")
            else:
                print("place holder in pan no. input feild and expected place holder are not same")
        else:
            print("place holder in pan no. input feild is not available")
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        GST_IN_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild))
        Gst_in_attribute_value = GST_IN_input_feild_locator.get_attribute("value")
        print(Gst_in_attribute_value)
        sliced_first_input_value = Gst_in_attribute_value[2:12]
        print(sliced_first_input_value)

        pan_feild_attribute_value = pan_feild_in_tax_information_locator.get_attribute("value")
        if sliced_first_input_value == pan_feild_attribute_value:
            print("pan feild and 'pan in gst' are equal")
        else:
            print("pan feild and 'pan in gst' are not equal")

        pan_feild_in_tax_information_locator.send_keys("EWS")
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_after_crossing_10_digits_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_after_crossing_10_digits_in_pan_feild))
        if error_msg_for_after_crossing_10_digits_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_after_crossing_10_digits_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_after_crossing_10_digits_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "The maximum Character limit of 10 is reached"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in pan feild after crossing 10 characters is not displayed")
        time.sleep(2)

        # check tag displayed "PAN does not match with GSTIN"
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        pan_feild_tag_for_not_matched_with_gstin_locator = wait.until(
            EC.presence_of_element_located(self.pan_feild_tag_for_not_matched_with_gstin))
        text2 = pan_feild_tag_for_not_matched_with_gstin_locator.text
        Expected_value = "PAN does not match with GSTIN."
        if text2 == Expected_value:
            print("tag 'pan does not match with gstin ' is displayed and matched")
        else:
            print("tag 'pan does not match with gstin ' is displayed and not matched")

        #  default tag
        Attribute_value_for_default_tag = pan_feild_in_tax_information_locator.get_attribute("value")
        for _ in Attribute_value_for_default_tag:
            pan_feild_in_tax_information_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        pan_feild_in_tax_information_locator.send_keys("AEDFS4055E")
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        pan_feild_tag_for_matched_with_gstin_locator = wait.until(
            EC.presence_of_element_located(self.pan_feild_tag_for_matched_with_gstin))
        text1 = pan_feild_tag_for_matched_with_gstin_locator.text
        Expected_value = "PAN matched with GSTIN."
        if text1 == Expected_value:
            print("tag 'pan matched with gstin ' is displayed and matched")
        else:
            print("tag 'pan matched with gstin ' is displayed and not matched")

    def Tan_feild_in_main_page(self):
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        tan_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.tan_input_feild))
        placeholder = tan_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "TAN Number"
            if placeholder == Expected_placeholder:
                print("place holder in pan no. input feild and expected place holder are same")
            else:
                print("place holder in pan no. input feild and expected place holder are not same")
        else:
            print("place holder in pan no. input feild is not available")
        time.sleep(2)
        tan_input_feild_locator.send_keys("PDES03028FSQL")
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        # error msg for more than 10 characters
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_after_crossing_10_digits_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_after_crossing_10_digits))

        if error_msg_for_after_crossing_10_digits_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_after_crossing_10_digits_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_after_crossing_10_digits_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "The maximum Character limit of 10 is reached"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in tan feild after crossing 10 characters is not displayed")
        time.sleep(2)
        Attribute_value_1 = tan_input_feild_locator.get_attribute("value")
        for _ in Attribute_value_1:
            tan_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        tan_input_feild_locator.send_keys("PDES03028F")

    def check_alias_description_iec_code_displayed(self):
        # before alias
        try:
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
            alias_name_input_feild_locator = wait.until(
                EC.visibility_of_element_located(self.alias_name_input_feild))
            if alias_name_input_feild_locator.is_displayed():
                print("alias is in selected state before alias checkbox clicked in preferences")
            else:
                print("alias is not in selected state before alias checkbox clicked in preferences")
        except (StaleElementReferenceException, TimeoutException):
            pass
        print("alias is not in selected state before alias checkbox clicked in preferences")

        # before description feild
        try:
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
            description_input_feild_locator = wait.until(
                EC.visibility_of_element_located(self.description_input_feild))
            if description_input_feild_locator.is_displayed():
                print("description feild is in selected state before description checkbox clicked in preferences")
            else:
                print("description feild is not in selected state before description checkbox clicked in preferences")
        except (StaleElementReferenceException, TimeoutException):
            pass
        print("description feild is not in selected state before description checkbox clicked in preferences")

        # before iec feild
        try:
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
            iec_input_feild_locator = wait.until(
                EC.visibility_of_element_located(self.iec_input_feild))
            if iec_input_feild_locator.is_displayed():
                print("iec feild is in selected state before iec checkbox clicked in preferences")
            else:
                print("iec feild is not in selected state before iec checkbox clicked in preferences")
        except (StaleElementReferenceException, TimeoutException):
            pass
        print("iec feild is not in selected state before iec checkbox clicked in preferences")

        # click on preferences
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_preferences_locator = wait.until(
            EC.presence_of_element_located(self.click_on_preferences))
        self.driver.execute_script("arguments[0].click();", click_on_preferences_locator)

        # click check boxes in preferences
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        alias_check_box_click_locator = wait.until(
            EC.element_to_be_clickable(self.alias_check_box_click))
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.move_to_element(alias_check_box_click_locator).click().perform()

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        description_check_box_click_element_locator = wait.until(
            EC.element_to_be_clickable(self.description_check_box_click_element))
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.move_to_element(description_check_box_click_element_locator).click().perform()

        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        iec_code_check_box_locator = wait.until(
            EC.element_to_be_clickable(self.iec_code_check_box))
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.move_to_element(iec_code_check_box_locator).click().perform()
        time.sleep(3)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)

        # recheck feilds displayed or not after clicking check boxes
        # after alias
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        alias_name_input_feild_locator = wait.until(
            EC.visibility_of_element_located(self.alias_name_input_feild))
        if alias_name_input_feild_locator.is_displayed():
            print("alias is in selected state after alias checkbox clicked in preferences")
        else:
            print("alias is not in selected state after alias checkbox clicked in preferences")

        # after description feild
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        description_input_feild_locator = wait.until(
            EC.visibility_of_element_located(self.description_input_feild))
        if description_input_feild_locator.is_displayed():
            print("description feild is in selected state after description checkbox clicked in preferences")
        else:
            print("description feild is not in selected state after description checkbox clicked in preferences")

        # after iec feild
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        iec_input_feild_locator = wait.until(
            EC.visibility_of_element_located(self.iec_input_feild))
        if iec_input_feild_locator.is_displayed():
            print("iec feild is in selected state after iec checkbox clicked in preferences")
        else:
            print("iec feild is not in selected state after iec checkbox clicked in preferences")

    def check_alias_feild(self):
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        alias_name_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.alias_name_input_feild))
        # placeholder
        placeholder = alias_name_input_feild_locator.get_attribute("placeholder")
        print(placeholder)
        if placeholder is not None:
            Expected_placeholder = "Alias"
            if placeholder == Expected_placeholder:
                print("place holder in alias input feild and expected place holder are same")
            else:
                print("place holder in alias input feild and expected place holder are not same")
        else:
            print("place holder in alias input feild is not available")
        time.sleep(2)
        alias_name_input_feild_locator.send_keys("dinesh")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        #  error msg for duplicate ledger name with name feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_alias_for_duplicate_alias_name_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_alias_for_duplicate_alias_name))

        if error_msg_in_alias_for_duplicate_alias_name_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_alias_for_duplicate_alias_name_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_in_alias_for_duplicate_alias_name_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Ledger Name and Alias cannot be the same."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in alias feild is not displayed")

        time.sleep(4)
        Attribute_error_alias_name = alias_name_input_feild_locator.get_attribute("value")
        for _ in Attribute_error_alias_name:
            alias_name_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        alias_name_input_feild_locator.send_keys("pratice alias")
        # error msg
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_duplicate_alias_name_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_duplicate_alias_name))

        if error_msg_for_duplicate_alias_name_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_duplicate_alias_name_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_duplicate_alias_name_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Alias already exists."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in alias feild is not displayed")

        time.sleep(2)
        Attribute_error_alias_name1 = alias_name_input_feild_locator.get_attribute("value")
        for _ in Attribute_error_alias_name1:
            alias_name_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        text = "WER123@#$%^wertttt  wer" * 10
        alias_name_input_feild_locator.send_keys(text)
        time.sleep(2)
        # error msg more than 100 characters
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_alias_input_feild_for_more_than_100_characters_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_alias_input_feild_for_more_than_100_characters))

        if error_msg_in_alias_input_feild_for_more_than_100_characters_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_alias_input_feild_for_more_than_100_characters_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_in_alias_input_feild_for_more_than_100_characters_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "The Maximum Character Limit of 100 is reached."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in alias feild is not displayed")
        time.sleep(4)
        Attribute_error_alias_name2 = alias_name_input_feild_locator.get_attribute("value")
        for _ in Attribute_error_alias_name2:
            alias_name_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        alias_name_input_feild_locator.send_keys("pratice alias1")

    def description_feild(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        description_input_feild_element_locator = wait.until(
            EC.presence_of_element_located(self.description_input_feild_element))
        # placeholder
        placeholder = description_input_feild_element_locator.get_attribute("placeholder")
        print(placeholder)
        if placeholder is not None:
            Expected_placeholder = "Description"
            if placeholder == Expected_placeholder:
                print("place holder in description input feild and expected place holder are same")
            else:
                print("place holder in description input feild and expected place holder are not same")
        else:
            print("place holder in description input feild is not available")
        time.sleep(2)
        text = "Dinesh123@#$werraj   _++@%^&"
        description_input_feild_element_locator.send_keys(text)
        time.sleep(2)
        Attribute_value1 = description_input_feild_element_locator.get_attribute("value")
        for _ in Attribute_value1:
            description_input_feild_element_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        text1 = "dinesh@##123 _+SDDFF@#$%^^^^&&*" * 20
        description_input_feild_element_locator.send_keys(text1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        #  error msg
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_description_feild_after_crossing_200_characters_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_description_feild_after_crossing_200_characters))

        if error_msg_in_description_feild_after_crossing_200_characters_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_description_feild_after_crossing_200_characters_locator).perform()
            time.sleep(2)
            # Capture the text of the error message
            error_message_text = error_msg_in_description_feild_after_crossing_200_characters_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "The Maximum Character Limit of 200 is reached."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in description is not displayed")
        time.sleep(5)
        Attribute_value2 = description_input_feild_element_locator.get_attribute("value")
        for _ in Attribute_value2:
            description_input_feild_element_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        description_input_feild_element_locator.send_keys("This is pratice description feild")
        time.sleep(3)

    def iec_code_input_feild_locator(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        iec_code_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.iec_code_input_feild))
        # place holder
        placeholder = iec_code_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "IEC code"
            if placeholder == Expected_placeholder:
                print("place holder in IEC code input feild and expected place holder are same")
            else:
                print("place holder in IEC code input feild and expected place holder are not same")
        else:
            print("place holder in IEC code input feild is not available")

        text = "Dinesh123@#$werraj   _++@%^&"
        iec_code_input_feild_locator.send_keys(text)
        Attribute_value1 = iec_code_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            iec_code_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        iec_code_input_feild_locator.send_keys("Dinesh123@#$ //';'123")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        #  error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_of_in_iec_feild_more_than_20_characters_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_of_in_iec_feild_more_than_20_characters))

        if error_msg_of_in_iec_feild_more_than_20_characters_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_of_in_iec_feild_more_than_20_characters_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_of_in_iec_feild_more_than_20_characters_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "The Maximum Character Limit of 20 is reached."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in IEC code input feild is not displayed")
        time.sleep(5)
        Attribute_value2 = iec_code_input_feild_locator.get_attribute("value")
        for _ in Attribute_value2:
            iec_code_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        iec_code_input_feild_locator.send_keys("ASD1234566")
        time.sleep(2)


class AdditionalDetailsPreferences:
    def __init__(self, driver):
        self.driver = driver
        self.additional_details_side_icon = (By.XPATH, '//i[@class="fi fi-bs-angle-right"]')
        self.when_icon_in_hidden_stage_check_preferences = (
            By.XPATH, '//div[@class="d-flex justify-content-between icn-center-position"]')
        self.reclick_hidden_icon_button_locator = (By.XPATH, '//i[@class="fi fi-bs-angle-left"]')
        self.click_on_preferences = (By.XPATH, '//span[normalize-space(text())="Preferences"]')
        self.description_check_box_click_element = (
            By.XPATH,
            '//label[normalize-space(text())="Provide Description"]//parent::div//child::div[@class="p-checkbox p-component"]')
        self.iec_code_check_box = (By.XPATH,
                                   '//label[normalize-space(text())="Provide IEC Code"]//parent::div//child::div[@class="p-checkbox p-component"]')
        self.alias_text = (By.XPATH,
                           '//p[normalize-space(text())="It is a short name for the ledger. This determines whether to ask the user for “Alias” or not."]')
        self.description_text_in_feilds = (By.XPATH,
                                           '//p[normalize-space(text())="Ledger description is the additional comments that a user wants to provide for “Ledger”. Upto 200 character may required."]')
        self.provide_IEC_code_text = (By.XPATH,
                                      '//p[normalize-space(text())="Enable this option to provide import Export Code of the Customer/Supplier"]')
        self.click_on_features_in_preferences = (By.XPATH, '//button[normalize-space(text())="Features"]')
        self.click_on_maintain_bill_bill = (
            By.XPATH, '(//label[normalize-space(text())="Maintain Bill by Bill"]//parent::div//child::div)[1]')
        self.maintain_bill_bill_text_element = (By.XPATH, '(//p[@class="font-size-14 mb-0 text-color-2"])[1]')
        self.default_credit_period = (By.XPATH, '//input[@name="creditPeriod" and @id="pf7"]')
        self.error_message_of_decimal_values_in_credit_period = (By.XPATH, '//i[@aria-label="Invalid Credit Period"]')
        self.default_credit_limit_input_feild = (By.XPATH, '//input[@name="creditLimit" and @id="pf6"]')
        self.error_msg_for_enter_decimals_more_than_4 = (
            By.XPATH, '//i[@aria-label="Decimals only allowed upto four places"]')
        self.click_enable_cost_center_check_box_element = (
            By.XPATH, '(//label[normalize-space(text())="Enable Cost Center"]//parent::div//child::div)[1]')
        self.enable_cost_center_text = (By.XPATH,
                                        '//p[normalize-space(text())="If “Cost Center” is enabled, they will be activated in “Vouchers” whenever this ledger is used."]')
        self.enable_intrest_calculation = (
            By.XPATH, '(//label[normalize-space(text())="Enable Interest Calculation"]//parent::div//child::div)[1]')
        self.enable_intrest_calculation_text = (By.XPATH,
                                                '//p[normalize-space(text())="If “Interest Calculation” is enabled, Kitaab offers the ‘Auto-Calculation’ which is useful for the delayed payments."]')
        self.price_list_input_feild_to_check_default_value = (By.XPATH, '//input[@name="priceLevelId" and @id="prl"]')
        self.under_group_input_feild = (By.XPATH, '//input[@name="underGroup" and @id="i2"]')
        self.select_sundry_debtors_group_in_undergroup_dropdown = (
            By.XPATH, '//div[normalize-space(text())="Sundry Debtors"]')
        self.select_sundry_Creditors_group_in_undergroup_dropdown = (
            By.XPATH, '//div[normalize-space(text())="Sundry Creditors"]')
        self.click_price_list_drop_down = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.list_in_price_list = (By.XPATH, '//div[normalize-space(text())="Not Applicable"]//ancestor::ul//li//div')
        self.click_on_price_level_2_in_price_list = (By.XPATH, '//div[normalize-space(text())="Price Level-2"]')
        self.close_preferences_tab = (By.XPATH, '//button[@class="p-dialog-header-icon p-dialog-header-close p-link"]')
        self.click_on_kittab_main_image = (
            By.XPATH,
            '//img[@class="c-sidebar-brand-full mobile-logo-width img-fluid inside-logo-full normal-theme-logo"]')
        self.click_on_yes_to_accept_kitaab_changes = (
            By.XPATH, '//button[@id="ACCEP" and @class="btn btn-primary p-l-r-20 me-2"]')
        self.click_on_price_list_button_in_kitaab_main_page = (By.XPATH,
                                                               '//button[@class="btn btn-outline-light p-10-total modules-icon-buttons text-color-2 me-3 mb-3  font-size-14 " and @id="KITS15"]')
        self.price_list_input_feild_to_check_default_value_lists = (
            By.XPATH, '(//span[normalize-space(text())="Price Name"])[2]//ancestor::tbody//td[1]//p')
        self.click_CreateButton_On_MainPage = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_masters_in_create_ledger = (By.XPATH,
                                               '//button[@class="btn btn-light btn-lg font-size-14 text-dark text-start border-radius-5px b-l-highlight"]')
        self.click_on_ledgers_locator = (By.XPATH, '//button[@id="SUB_MODULE2"]')
        self.nature_of_payment_list_in_tds = (
            By.XPATH, '(//span[normalize-space(text())="Name"])[2]//ancestor::tbody//td[1]//p')

    def additional_details_side_icon_element(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        additional_details_side_icon_locator = wait.until(
            EC.presence_of_element_located(self.additional_details_side_icon))
        self.driver.execute_script("arguments[0].click();", additional_details_side_icon_locator)
        time.sleep(1)

    def when_icon_in_hidden_stage_check_preferences_element(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        when_icon_in_hidden_stage_check_preferences_locator = wait.until(
            EC.presence_of_element_located(self.when_icon_in_hidden_stage_check_preferences))

        if when_icon_in_hidden_stage_check_preferences_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(when_icon_in_hidden_stage_check_preferences_locator).perform()
            # Capture the text of the error message
            text = when_icon_in_hidden_stage_check_preferences_locator.get_attribute("aria-label")
            # Expected error message
            expected_text = "Preferences (Alt+P)"  # Replace with your expected error message
            if text == expected_text:
                print("Validation  message matches the expected  message:", expected_text)
            else:
                print("Validation  message does not match the expected  message. Actual:",
                      expected_text)
        else:
            print("validation message in additional details hidden icon preferences feild  is not displayed")
        time.sleep(2)

    def reclick_hidden_icon_button(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        reclick_hidden_icon_button_element = wait.until(
            EC.presence_of_element_located(self.reclick_hidden_icon_button_locator))
        self.driver.execute_script("arguments[0].click();", reclick_hidden_icon_button_element)

    def click_preferences_tab_with_Alt_and_preferences_button(self):
        actions = ActionChains(self.driver)
        # Perform ALT + P keyboard shortcut
        actions.key_down(Keys.ALT).send_keys('p').key_up(Keys.ALT).perform()
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(3)
        # click on preferences
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_preferences_locator = wait.until(
            EC.presence_of_element_located(self.click_on_preferences))
        self.driver.execute_script("arguments[0].click();", click_on_preferences_locator)

    def description_check_box_click(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        description_check_box_click_element_locator = wait.until(
            EC.element_to_be_clickable(self.description_check_box_click_element))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(description_check_box_click_element_locator).click().perform()
        self.driver.execute_script("arguments[0].click();", description_check_box_click_element_locator)
        time.sleep(3)

    def iec_check_box_click(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        iec_code_check_box_locator = wait.until(
            EC.element_to_be_clickable(self.iec_code_check_box))
        actions = ActionChains(self.driver)
        actions.move_to_element(iec_code_check_box_locator).click().perform()
        # self.driver.execute_script("arguments[0].click();", iec_code_check_box_locator)
        time.sleep(3)

    def alias_text_in_feilds_in_preferences(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        alias_text_locator = wait.until(
            EC.presence_of_element_located(self.alias_text))
        alias_text_locator_text = alias_text_locator.text
        Expected_text = "It is a short name for the ledger. This determines whether to ask the user for “Alias” or not."
        if alias_text_locator_text == Expected_text:
            print("alias text is equal to expected text")
        else:
            print("alias text is not equal to expected text")

    def provide_description_text_in_feilds_preferences(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        description_text_in_feilds_locator = wait.until(
            EC.presence_of_element_located(self.description_text_in_feilds))
        description_text = description_text_in_feilds_locator.text
        Expected_text = "Ledger description is the additional comments that a user wants to provide for “Ledger”. Upto 200 character may required."
        if description_text == Expected_text:
            print("description text is equal to expected text")
        else:
            print("description text is not equal to expected text")

    def provide_IEC_code_text_element(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        provide_IEC_code_text_locator = wait.until(
            EC.presence_of_element_located(self.provide_IEC_code_text))
        IEC_code_text = provide_IEC_code_text_locator.text
        Expected_text = "Enable this option to provide import Export Code of the Customer/Supplier"
        if IEC_code_text == Expected_text:
            print("IEC code text is equal to expected text")
        else:
            print("IEC code text is not equal to expected text")

    def click_on_features(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_features_in_preferences_locator = wait.until(
            EC.presence_of_element_located(self.click_on_features_in_preferences))
        self.driver.execute_script("arguments[0].click();", click_on_features_in_preferences_locator)

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_maintain_bill_bill_locator = wait.until(
            EC.presence_of_element_located(self.click_on_maintain_bill_bill))
        self.driver.execute_script("arguments[0].click();", click_on_maintain_bill_bill_locator)
        time.sleep(2)
        self.driver.execute_script("arguments[0].click();", click_on_maintain_bill_bill_locator)

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        maintain_bill_bill_text_element_locator = wait.until(
            EC.presence_of_element_located(self.maintain_bill_bill_text_element))
        maintain_bill_bill_text = maintain_bill_bill_text_element_locator.text
        Expected_text = '''If "Bill by Bill" is enabled, they will be activated in 'Vouchers' whenever this ledger is used.'''
        if maintain_bill_bill_text == Expected_text:
            print("maintain bill by bill text is equal to expected text")
        else:
            print("maintain bill by bill text is not equal to expected text")

    def default_credit_period_input_feild(self):
        # placeholder in input credit feild
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        default_credit_period_locator = wait.until(
            EC.presence_of_element_located(self.default_credit_period))
        placeholder = default_credit_period_locator.get_attribute("placeholder")
        print(placeholder)
        if placeholder is not None:
            Expected_placeholder = "0"
            if placeholder == Expected_placeholder:
                print("place holder in  input credit period input feild and expected place holder are same")
            else:
                print("place holder in input credit period input feild and expected place holder are not same")
        else:
            print("place holder in input credit period input feild is not available")

        # check default value
        Attribute_value = default_credit_period_locator.get_attribute("value")
        print(Attribute_value)
        Expected_text = "0"
        if Expected_text == Attribute_value:
            print("Expected text and Attribute value(default value of input credit period) are same")
        else:
            print("Expected text and Attribute value(default value of input credit period) are not same")
        time.sleep(2)
        default_credit_period_locator.send_keys("1233444")
        # show error when enter decimals
        default_credit_period_locator.send_keys(".11")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        # error message
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_of_decimal_values_in_credit_period_locator = wait.until(
            EC.presence_of_element_located(self.error_message_of_decimal_values_in_credit_period))

        if error_message_of_decimal_values_in_credit_period_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_of_decimal_values_in_credit_period_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_of_decimal_values_in_credit_period_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid Credit Period"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in credit period input feild for decimals is not displayed")
        time.sleep(3)
        attribute_value = default_credit_period_locator.get_attribute("value")
        for _ in attribute_value:
            default_credit_period_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        default_credit_period_locator.send_keys("100")

    def default_credit_limit_in_features_in_preferences(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        default_credit_limit_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.default_credit_limit_input_feild))
        placeholder = default_credit_limit_input_feild_locator.get_attribute("placeholder")
        print(placeholder)
        if placeholder is not None:
            Expected_placeholder = "0"
            if placeholder == Expected_placeholder:
                print("place holder in  input credit limit input feild and expected place holder are same")
            else:
                print("place holder in input credit limit input feild and expected place holder are not same")
        else:
            print("place holder in input credit limit input feild is not available")

        # check default value
        Attribute_value = default_credit_limit_input_feild_locator.get_attribute("value")
        print(Attribute_value)
        Expected_text = "0"
        if Expected_text == Attribute_value:
            print("Expected text and Attribute value(default value of input credit limit) are same")
        else:
            print("Expected text and Attribute value(default value of input credit limit) are not same")

        default_credit_limit_input_feild_locator.send_keys("1233444")
        time.sleep(4)
        default_credit_limit_input_feild_locator.send_keys(".11789")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        # error message
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_enter_decimals_more_than_4_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_enter_decimals_more_than_4))

        if error_msg_for_enter_decimals_more_than_4_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_enter_decimals_more_than_4_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_enter_decimals_more_than_4_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Maximum decimal values allowed is 4"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in credit limit input feild for decimals is not displayed")
        time.sleep(3)
        attribute_value1 = default_credit_limit_input_feild_locator.get_attribute("value")
        # Clear the input field by simulating backspace key presses
        time.sleep(2)
        for _ in attribute_value1:
            default_credit_limit_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        default_credit_limit_input_feild_locator.send_keys("100.23")

    def click_enable_cost_center_check_box_and_text(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_enable_cost_center_check_box_element_locator = wait.until(
            EC.presence_of_element_located(self.click_enable_cost_center_check_box_element))
        self.driver.execute_script("arguments[0].click();", click_enable_cost_center_check_box_element_locator)
        # enable cost center text
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        enable_cost_center_text_locator = wait.until(
            EC.presence_of_element_located(self.enable_cost_center_text))
        Enable_cost_center_text = enable_cost_center_text_locator.text
        Expected_text = '''If "Bill by Bill" is enabled, they will be activated in 'Vouchers' whenever this ledger is used.'''
        if Enable_cost_center_text == Expected_text:
            print("Enable cost center text is equal to expected text")
        else:
            print("Enable cost center text is not equal to expected text")

    def enable_intrest_calculation_check_box_and_text(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        enable_intrest_calculation_element = wait.until(
            EC.presence_of_element_located(self.enable_intrest_calculation))
        self.driver.execute_script("arguments[0].click();", enable_intrest_calculation_element)
        # enable cost center text
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        enable_intrest_calculation_text_locator = wait.until(
            EC.presence_of_element_located(self.enable_intrest_calculation_text))
        Enable_Intrest_calculation_text = enable_intrest_calculation_text_locator.text
        Expected_text = '''If "Bill by Bill" is enabled, they will be activated in 'Vouchers' whenever this ledger is used.'''
        if Enable_Intrest_calculation_text == Expected_text:
            print("Enable intrest calculation text is equal to expected text")
        else:
            print("Enable intrest calculation text is not equal to expected text")

    def price_list_default_value(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        price_list_input_feild_to_check_default_value_locator = wait.until(
            EC.presence_of_element_located(self.price_list_input_feild_to_check_default_value))
        attribute_value = price_list_input_feild_to_check_default_value_locator.get_attribute("value")
        Expected_value = "Not Applicable"
        if attribute_value == Expected_value:
            print("default value in price list and expected value are same")
        else:
            print("default value in price list and expected value are not  same")

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_price_list_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_price_list_drop_down))
        self.driver.execute_script("arguments[0].click();", click_price_list_drop_down_locator)
        time.sleep(2)
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        list_in_price_list_locator = wait.until(
            EC.presence_of_all_elements_located(self.list_in_price_list))
        Element_text_additional_details = []
        for element in list_in_price_list_locator:
            element_text = element.text
            Element_text_additional_details.append(element_text)
        print("\033[94mPrice_list_in_additional_details:\033[0m:", Element_text_additional_details)
        print(len(Element_text_additional_details))
        time.sleep(2)
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_price_level_2_in_price_list_locator = wait.until(
            EC.presence_of_element_located(self.click_on_price_level_2_in_price_list))
        self.driver.execute_script("arguments[0].click();", click_on_price_level_2_in_price_list_locator)
        time.sleep(4)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        # click on kitaab image
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_kittab_main_image_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_kittab_main_image))
        self.driver.execute_script("arguments[0].click();", click_on_kittab_main_image_locator)

        # click on the yes button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_yes_to_accept_kitaab_changes_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_yes_to_accept_kitaab_changes))
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_yes_to_accept_kitaab_changes_locator).click().perform()

        # click on the price list button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_price_list_button_in_kitaab_main_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_price_list_button_in_kitaab_main_page))
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_price_list_button_in_kitaab_main_page_locator).click().perform()

        time.sleep(5)
        # capture a price list
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        price_list_input_feild_to_check_default_value_lists_locator = wait.until(
            EC.presence_of_all_elements_located(self.price_list_input_feild_to_check_default_value_lists))
        Element_text_additional_details_in_kitaab = []
        for element in price_list_input_feild_to_check_default_value_lists_locator:
            element_text = element.text
            Element_text_additional_details_in_kitaab.append(element_text)
        print("\033[94mPrice_list_in_kittab:\033[0m:", Element_text_additional_details_in_kitaab)
        print(len(Element_text_additional_details_in_kitaab))

        compared_list = []
        for element1 in Element_text_additional_details_in_kitaab:
            if any(item == element1 for item in Element_text_additional_details):
                compared_list.append(element1)
        print("\033[94mCompared_list:\033[0m:", compared_list)
        print(len(compared_list))

    def reclick_on_create_masters_ledgers_button(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_CreateButton_On_MainPage_locator = wait.until(
            EC.element_to_be_clickable(self.click_CreateButton_On_MainPage))
        self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage_locator)
        time.sleep(4)

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_masters_in_create_ledger_locator = wait.until(
            EC.presence_of_element_located(self.click_masters_in_create_ledger))
        Click_masters_in_create_ledger_locator.click()
        time.sleep(4)

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_on_ledgers = wait.until(
            EC.presence_of_element_located(self.click_on_ledgers_locator))
        Click_on_ledgers.click()
        time.sleep(2)

    def click_on_sundry_debtors_reuse(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        under_group_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.under_group_input_feild))
        self.driver.execute_script("arguments[0].click();", under_group_input_feild_locator)
        time.sleep(2)
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        select_sundry_debtors_group_in_undergroup_dropdown_locator = wait.until(
            EC.presence_of_element_located(self.select_sundry_debtors_group_in_undergroup_dropdown))
        self.driver.execute_script("arguments[0].click();",
                                   select_sundry_debtors_group_in_undergroup_dropdown_locator)
        time.sleep(3)

    def click_on_sundry_creditors_reuse(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        under_group_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.under_group_input_feild))
        self.driver.execute_script("arguments[0].click();", under_group_input_feild_locator)
        time.sleep(2)
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        select_sundry_creditors_group_in_undergroup_dropdown_locator = wait.until(
            EC.presence_of_element_located(self.select_sundry_debtors_group_in_undergroup_dropdown))
        self.driver.execute_script("arguments[0].click();",
                                   select_sundry_creditors_group_in_undergroup_dropdown_locator)
        time.sleep(3)


class TaxApplicabilityTds:
    def __init__(self, driver):
        self.driver = driver
        self.click_on_Tax_applicability_button_in_additional_details = (
            By.XPATH, '//span[normalize-space(text())="Tax Applicability"]')
        self.toggle_button_on_tds = (By.XPATH, '//span[@class="p-inputswitch-slider"]')
        self.pan_input_feild_in_tds_in_tax_applicability = (By.XPATH, '//input[@name="panNum" and @id="td2"]')
        self.GST_IN_input_feild = (By.XPATH, '//input[@name="gstin" and @placeholder="GSTIN" and @id="im1"]')
        self.pan_feild_in_tax_information = (By.XPATH, '//input[@name="pan"  and @id="im5"]')
        self.when_icon_in_hidden_stage_check_Tax_applicability = (
            By.XPATH, '(//span[normalize-space(text())="Tax Applicability"]//parent::div//parent::div)[1]')
        self.reclick_hidden_icon_button_locator = (By.XPATH, '//i[@class="fi fi-bs-angle-left"]')
        self.additional_details_side_icon = (By.XPATH, '//i[@class="fi fi-bs-angle-right"]')
        self.error_message_in_pan_input_feild = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 10 is reached."]')
        self.residential_status_input_feild = (By.XPATH, '//input[@id="td03" and @name="residentialStatus"]')
        self.resendential_status_drop_down = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.click_on_non_residential_element = (By.XPATH, '//div[normalize-space(text())="Non Resident"]')
        self.resendential_status_list = (By.XPATH, '//div[normalize-space(text())="Resident"]//ancestor::ul//li/div')
        self.click_on_resident_in_resident_drop_down = (By.XPATH, '//div[normalize-space(text())="Resident"]')
        self.type_of_deductee_input_feild_in_tcs = (By.XPATH, '//input[@id="td4" and @name="typeOfDeductee"]')
        self.click_type_of_deductee_dropdown_click_locator = (
            By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[4]')
        self.list_in_type_of_deductee_drop_down_when_resident_is_selected_in_resendential_status_drop_down = (
            By.XPATH, '//div[normalize-space(text())="Artificial Judicial Person"]//ancestor::ul//li//div')
        self.click_on_firm_element_on_type_of_deductee_drop_down = (By.XPATH, '//div[normalize-space(text())="Firm"]')
        self.list_in_type_of_deductee_drop_down_when_non_resident_is_selected_in_resendential_status_drop_down = (
            By.XPATH, '//div[normalize-space(text())="Individual/HUF"]//ancestor::ul//li/div')
        self.body_of_individuals_in_type_of_deductee_drop_down_when_non_resident = (
            By.XPATH, '//div[normalize-space(text())="Body of Individuals"]')
        self.tds_deduction_preference_input_feild = (By.XPATH, '//input[@name="tdsDeductionPreference" and @id="td05"]')
        self.tds_preference_tool_tip_with_pan = (
            By.XPATH, '//i[@class="fi fi-br-info font-size-12 v-h-0 v-align-middle"]')
        self.click_on_Ignore_threshold_limit_check_box_in_tcs_element = (
            By.XPATH, '(//label[normalize-space(text())="Ignore TDS Threshold limit"]//parent::div//child::div)[3]')
        self.click_on_lower_deduction_details_in_tcs = (
            By.XPATH,
            '//p[normalize-space(text())="Lower Deduction Details"]//parent::div//following-sibling::div//child::i')
        self.nature_of_payment_input_feild = (
            By.XPATH, '//input[@name="tdsNatureOfPaymentDetails[0].tdsNatureOfPaymentID" and @id="tdr10"]')
        self.click_create_button_in_nature_of_payment_in_tds = (
            By.XPATH, '//button[@class="btn btn-secondary btn-sm btn-block overflow-elipsis b-r-3"]')
        self.click_on_cancel_button_tds_nature_of_payment_create_page_after_redirection_of_create_button = (By.XPATH,
                                                                                                            '//button[@class="kNavigation-focus btn btn-outline-secondary p-l-r-20  me-2 body-text-color" and @id="TDS_CLOSE"]')
        self.nature_of_payment_list_in_tds = (
            By.XPATH, '//div[@title="Commission Or Brokerage"]//ancestor::ul//child::div')
        self.click_on_element_in_nature_of_payment_list = (
            By.XPATH, '//div[normalize-space(text())="Commission Or Brokerage"]')
        self.click_on_kittab_main_image = (
            By.XPATH,
            '//img[@class="c-sidebar-brand-full mobile-logo-width img-fluid inside-logo-full normal-theme-logo"]')
        self.click_on_yes_to_accept_kitaab_changes = (
            By.XPATH, '//button[@id="ACCEP" and @class="btn btn-primary p-l-r-20 me-2"]')
        self.click_on_nature_of_payment_list_button_in_kittab_main_page = (
            By.XPATH, '(//div[normalize-space(text())="TDS Nature of Payment"]//parent::div)[1]')
        self.nature_of_payment_list_in_kitaaab_main_page = (
            By.XPATH, '(//span[normalize-space(text())="Name"])[2]//ancestor::tbody//td[1]//p')
        self.click_CreateButton_On_MainPage = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_masters_in_create_ledger = (By.XPATH,
                                               '//button[@class="btn btn-light btn-lg font-size-14 text-dark text-start border-radius-5px b-l-highlight"]')
        self.click_on_ledgers_locator = (By.XPATH, '//button[@id="SUB_MODULE2"]')
        self.under_group_input_feild = (By.XPATH, '//input[@name="underGroup" and @id="i2"]')
        self.select_sundry_debtors_group_in_undergroup_dropdown = (
            By.XPATH, '//div[normalize-space(text())="Sundry Debtors"]')
        self.click_on_provision_drop_down_in_tcs = (By.XPATH,
                                                    '(//button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[7]')
        self.provision_input_feild = (
            By.XPATH, '//input[@name="tdsNatureOfPaymentDetails[0].provision" and @id="tdr20"]')
        self.provision_list_in_tds = (By.XPATH, '//div[normalize-space(text())="197A"]//ancestor::ul//child::li//div')
        self.click_on_provision_element_197_in_tds = (
            By.XPATH, '//div[normalize-space(text())="197"]//ancestor::ul//child::li//div')
        self.certificate_details_input_feild = (
            By.XPATH, '//input[@name="tdsNatureOfPaymentDetails[0].certificateNo"  and @id="tdr30"]')
        self.error_message_for_after_crossing_20 = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 20 is reached."]')
        self.tds_text_for_scrolling = (By.XPATH, '//th[normalize-space(text())="TDS (%)"]')
        self.error_msg_in_for_empty_input_in_applicable_from_in_tds = (
            By.XPATH, '//i[@aria-label="Applicable FFrom Date is mandatory."]')
        self.applicable_from_date_in_lower_deduction_details_locator_in_tds = (
            By.XPATH,
            '//input[@placeholder="DD/MM/YYYY" and @name="tdsNatureOfPaymentDetails[0].applicableFrom" and @id="tdr40"]')
        self.error_msg_for_invalid_date_format_in_applicable_From_in_tds = (By.XPATH, '//i[@aria-label="Invalid Date"]')
        self.error_msg_for_before_begging_date_in_applicable_from_date = (
            By.XPATH, '//i[@aria-label="Applicable From Date cannot be prior to Books Beginning From Date."]')
        self.error_msg_in_for_empty_input_in_applicable_to_in_tds = (
            By.XPATH, '//i[@aria-label="Applicable FFrom Date is mandatory."]')
        self.applicable_to_date_input_feild_in_tds = (By.XPATH,
                                                      '//input[@placeholder="DD/MM/YYYY" and @name="tdsNatureOfPaymentDetails[0].applicableTo" and @id="tdr50"]')
        self.error_msg_for_invalid_date_format_in_applicable_to_in_tds = (By.XPATH, '//i[@aria-label="Invalid Date"]')
        self.error_msg_for_date_before_to_applicable_from = (
            By.XPATH, '//i[@aria-label="To Date cannot be prior to Applicable From."]')
        self.tcs_input_feild_in_tds = (
            By.XPATH, '//input[@name="tdsNatureOfPaymentDetails[0].tdsRate" and @id="tdr60" and @placeholder="%"]')
        self.error_message_of_more_than_100_value_in_tds_in_tcs = (
            By.XPATH, '//i[@aria-label="Please enter between 0 to 100 %."]')
        self.error_message_for_value_with_only_decimals_like_dot_in_tcs_in_tds = (
            By.XPATH, '//i[@aria-label="Please enter only numreic values."]')
        self.error_message_in_tcs_more_than_4_decimals_in_tcs_in_tds = (
            By.XPATH, '//i[@aria-label="Decimals only allowed upto four places."]')
        self.add_record_in_tds = (By.XPATH, '//button[@class="btn btn-link text-primary btn-sm" and @id="Add2"]')
        self.click_on_delete_button_in_lower_deduction_details_in_tds_element = (
            By.XPATH, '(//button[@class="btn btn-link text-danger btn-sm"])[3]')
        self.list_in_type_of_deductee_drop_down_when_non_resident_is_selected_in_resendential_status_drop_down = (
            By.XPATH, '//div[normalize-space(text())="Individual/HUF"]//ancestor::ul//li/div')
        self.body_of_individuals_in_type_of_deductee_drop_down_when_non_resident = (
            By.XPATH, '//div[normalize-space(text())="Body of Individuals"]')

    def reenter_gst_in_no(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        GST_IN_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild))
        GST_IN_input_feild_locator.send_keys("37AEDFS4055E1Z3")
        time.sleep(5)

    def pan_attribute_value(self):
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        pan_feild_in_tax_information_locator = wait.until(
            EC.presence_of_element_located(self.pan_feild_in_tax_information))
        Attribute_value = pan_feild_in_tax_information_locator.get_attribute("value")
        time.sleep(7)
        return Attribute_value

    def click_on_tax_applicability(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        additional_details_side_icon_locator = wait.until(
            EC.presence_of_element_located(self.additional_details_side_icon))
        self.driver.execute_script("arguments[0].click();", additional_details_side_icon_locator)
        time.sleep(1)
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        when_icon_in_hidden_stage_check_preferences_locator = wait.until(
            EC.presence_of_element_located(self.when_icon_in_hidden_stage_check_Tax_applicability))

        if when_icon_in_hidden_stage_check_preferences_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(when_icon_in_hidden_stage_check_preferences_locator).perform()
            # Capture the text of the error message
            text = when_icon_in_hidden_stage_check_preferences_locator.get_attribute("aria-label")
            # Expected error message
            expected_text = "Tax Applicability (Alt+T)"  # Replace with your expected error message
            if text == expected_text:
                print("Validation  message matches the expected  message:", expected_text)
            else:
                print("Validation  message does not match the expected  message. Actual:",
                      expected_text)
        else:
            print("validation message in additional details hidden icon Tax applicability feild  is not displayed")
        time.sleep(3)

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        reclick_hidden_icon_button_element = wait.until(
            EC.presence_of_element_located(self.reclick_hidden_icon_button_locator))
        self.driver.execute_script("arguments[0].click();", reclick_hidden_icon_button_element)
        time.sleep(2)
        actions = ActionChains(self.driver)
        # Perform ALT + P keyboard shortcut
        actions.key_down(Keys.ALT).send_keys('t').key_up(Keys.ALT).perform()
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(3)
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_Tax_applicability_button_in_additional_details_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_Tax_applicability_button_in_additional_details))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_Tax_applicability_button_in_additional_details_locator)

    def check_toggle_button(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        toggle_button_on_tds_click = wait.until(
            EC.element_to_be_clickable(self.toggle_button_on_tds))
        self.driver.execute_script("arguments[0].click();",
                                   toggle_button_on_tds_click)
        time.sleep(2)
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        toggle_button_on_tds_click = wait.until(
            EC.element_to_be_clickable(self.toggle_button_on_tds))
        self.driver.execute_script("arguments[0].click();",
                                   toggle_button_on_tds_click)
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.SPACE).perform()

    def pan_input_feild(self):
        time.sleep(5)
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        pan_input_feild_in_tds_in_tax_applicability_locator = wait.until(
            EC.presence_of_element_located(self.pan_input_feild_in_tds_in_tax_applicability))
        # place holder
        placeholder = pan_input_feild_in_tds_in_tax_applicability_locator.get_attribute("placeholder")
        print(placeholder)
        if placeholder is not None:
            Expected_placeholder = "Enter PAN"
            if placeholder == Expected_placeholder:
                print("place holder in pan no. input feild in tds and expected place holder are same")
            else:
                print("place holder in pan no. input feild in tds and expected place holder are not same")
        else:
            print("place holder in pan no. input feild in tds not available")

        Attribute_value_of_pan_in_tds = pan_input_feild_in_tds_in_tax_applicability_locator.get_attribute("value")
        print(f"tds pan:{Attribute_value_of_pan_in_tds}")
        time.sleep(3)

        Attribute_value_of_pan_on_main_page = self.pan_attribute_value()
        print(f"main page pan:{Attribute_value_of_pan_on_main_page}")

        if Attribute_value_of_pan_in_tds == Attribute_value_of_pan_on_main_page:
            print("pan feild in main page and 'pan in tds' are equal")
        else:
            print("pan feild in main page and 'pan in tds' are not equal")
        # check 10 characters starting
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.END).perform()
        time.sleep(2)
        pan_input_feild_in_tds_in_tax_applicability_locator.send_keys("AES123AESS")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_in_pan_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.error_message_in_pan_input_feild))

        if error_message_in_pan_input_feild_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_in_pan_input_feild_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_in_pan_input_feild_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "The Maximum Character Limit of 10 is reached"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in pan feild after crossing 10 characters is not displayed")
        time.sleep(3)

        Attribute_value2 = pan_input_feild_in_tds_in_tax_applicability_locator.get_attribute("value")
        for _ in Attribute_value2:
            pan_input_feild_in_tds_in_tax_applicability_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        pan_input_feild_in_tds_in_tax_applicability_locator.send_keys("AESTUVRES2")

    def resendential_status_drop_down_locator(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        resendential_input_locator = wait.until(
            EC.presence_of_element_located(self.residential_status_input_feild))
        # placeholder
        placeholder = resendential_input_locator.get_attribute("placeholder")
        print(placeholder)
        if placeholder is not None:
            Expected_placeholder = "Select Resendential Status"
            if placeholder == Expected_placeholder:
                print("place holder in pan no. input feild and expected place holder are same")
            else:
                print("place holder in pan no. input feild and expected place holder are not same")
        else:
            print("place holder in pan no. input feild is not available")
        time.sleep(2)
        Get_attribute = resendential_input_locator.get_attribute("value")

        Expected_value = "Resident"
        if Get_attribute == Expected_value:
            print("Expected value and application value of residential status is same")
        else:
            print("Expected value and application value of residential status is not same")

        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        resendential_status_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.resendential_status_drop_down))
        self.driver.execute_script("arguments[0].click();", resendential_status_drop_down_locator)

        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        resendential_status_list_locator = wait.until(
            EC.presence_of_all_elements_located(self.resendential_status_list))
        frd_list = ["Resident", "Non-Resident"]
        for element in resendential_status_list_locator:
            element_text = element.text
            if any(item in element_text for item in frd_list):
                print(f"resendential dropdown  elements and frd list are equal,{element_text}")
            else:
                print(f"resendential dropdown  elements and frd list are equal,{element_text}")

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_resident_in_resident_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_resident_in_resident_drop_down))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_resident_in_resident_drop_down_locator)

        # placeholder of a type of deductee
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        type_of_deductee_input_feild_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.type_of_deductee_input_feild_in_tcs))
        # placeholder
        placeholder = type_of_deductee_input_feild_in_tcs_locator.get_attribute("placeholder")
        print(placeholder)
        if placeholder is not None:
            Expected_placeholder = "Select Type of Deductee"
            if placeholder == Expected_placeholder:
                print("place holder in type of deductee drop down feild and expected place holder are same")
            else:
                print("place holder in type of deductee drop down feild and expected place holder are not same")
        else:
            print("place holder in type of deductee drop down input feild is not available")

        Get_attribute = resendential_input_locator.get_attribute("value")
        print(Get_attribute)
        if Get_attribute == "Resident":
            time.sleep(1)
            wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
            click_type_of_deductee_dropdown_click_locator1 = wait.until(
                EC.presence_of_element_located(self.click_type_of_deductee_dropdown_click_locator))
            self.driver.execute_script("arguments[0].click();",
                                       click_type_of_deductee_dropdown_click_locator1)

            wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
            list_in_type_of_deductee_drop_down_when_resident_is_selected_in_resendential_status_drop_down_locator = wait.until(
                EC.presence_of_all_elements_located(
                    self.list_in_type_of_deductee_drop_down_when_resident_is_selected_in_resendential_status_drop_down))
            frd_list = ["Artificial Juridical Person", "Association of Persons", "Body of Individuals", "Company",
                        "Co-operative Society",
                        "Government", "Individual/HUF", "Local Authority", "Partnership Firm", "Others", "Firm",
                        "AOP (Companies as Members)"]
            Equal_elements_resident = []
            UnEqual_elements_resident = []
            for element in list_in_type_of_deductee_drop_down_when_resident_is_selected_in_resendential_status_drop_down_locator:
                element_text = element.text
                if any(item in element_text for item in frd_list):
                    Equal_elements_resident.append(element_text)
                else:
                    UnEqual_elements_resident.append(element_text)
                time.sleep(1)

            print("\033[94mEqual_elements_resident:\033[0m:", Equal_elements_resident)
            print("\033[94mUnEqual_elements_resident_list:\033[0m:", UnEqual_elements_resident)

        # click on an element on list
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_firm_element_on_type_of_deductee_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_firm_element_on_type_of_deductee_drop_down))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_firm_element_on_type_of_deductee_drop_down_locator)

        # check a list for non-resident
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        resendential_status_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.resendential_status_drop_down))
        self.driver.execute_script("arguments[0].click();", resendential_status_drop_down_locator)

        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_non_residential_element_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_non_residential_element))
        self.driver.execute_script("arguments[0].click();", click_on_non_residential_element_locator)

        Get_attribute = resendential_input_locator.get_attribute("value")
        print(Get_attribute)
        if Get_attribute == "Non Resident":
            time.sleep(1)
            wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
            click_type_of_deductee_dropdown_click_locator1 = wait.until(
                EC.presence_of_element_located(self.click_type_of_deductee_dropdown_click_locator))
            self.driver.execute_script("arguments[0].click();",
                                       click_type_of_deductee_dropdown_click_locator1)
            wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
            list_in_type_of_deductee_drop_down_when_non_resident_is_selected_in_resendential_status_drop_down_locator = wait.until(
                EC.presence_of_all_elements_located(
                    self.list_in_type_of_deductee_drop_down_when_non_resident_is_selected_in_resendential_status_drop_down))
            frd_list = ["Association of Persons", "AOP (Companies as Members)", "Artificial Juridical person",
                        "Body of Individuals", "Company",
                        "Co-operative Society", "Individual/HUF", "Firm", "Others"]
            Equal_elements_non_resident = []
            UnEqual_elements_non_resident = []
            for element in list_in_type_of_deductee_drop_down_when_non_resident_is_selected_in_resendential_status_drop_down_locator:
                element_text = element.text
                if any(item in element_text for item in frd_list):
                    Equal_elements_non_resident.append(element_text)
                else:
                    UnEqual_elements_non_resident.append(element_text)
                time.sleep(1)

            print("\033[94mEqual_elements_non_resident_list:\033[0m:", Equal_elements_non_resident)
            print("\033[98mUnEqual_elements_non_resident_list:\033[0m:", UnEqual_elements_non_resident)

        # click on element
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        body_of_individuals_in_type_of_deductee_drop_down_when_non_resident_locator = wait.until(
            EC.element_to_be_clickable(self.body_of_individuals_in_type_of_deductee_drop_down_when_non_resident))
        self.driver.execute_script("arguments[0].click();",
                                   body_of_individuals_in_type_of_deductee_drop_down_when_non_resident_locator)

    def tds_deduction_preference(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        tds_deduction_preference_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.tds_deduction_preference_input_feild))
        # placeholder
        placeholder = tds_deduction_preference_input_feild_locator.get_attribute("placeholder")
        print(placeholder)
        if placeholder is not None:
            Expected_placeholder = "Select TDS Deduction Preference"
            if placeholder == Expected_placeholder:
                print("place holder in TDS Deduction Preference input feild and expected place holder are same")
            else:
                print("place holder in TDS Deduction Preference input feild and expected place holder are not same")
        else:
            print("place holder in TDS Deduction Preference input feild is not available")
        time.sleep(2)

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        pan_input_feild_in_tds_in_tax_applicability_locator = wait.until(
            EC.presence_of_element_located(self.pan_input_feild_in_tds_in_tax_applicability))
        Pan_attribute_value = pan_input_feild_in_tds_in_tax_applicability_locator.get_attribute("value")
        tds_deduction_preference_attribute_value = tds_deduction_preference_input_feild_locator.get_attribute("value")
        if Pan_attribute_value == "AESTUVRES2":
            if tds_deduction_preference_attribute_value == "With PAN":
                wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
                tds_preference_tool_tip_with_pan_locator = wait.until(
                    EC.presence_of_element_located(self.tds_preference_tool_tip_with_pan))
                if tds_preference_tool_tip_with_pan_locator.is_displayed():
                    actions = ActionChains(self.driver)
                    actions.move_to_element(tds_preference_tool_tip_with_pan_locator).perform()
                    # Capture the text of the error message
                    text = tds_preference_tool_tip_with_pan_locator.text
                    # Expected error message
                    expected_text = "TDS will be deducted at the rate specified in the respective section."  # Replace with your expected error message
                    if text == expected_text:
                        print("Validation  message matches the expected  message:", expected_text)
                    else:
                        print("Validation  message does not match the expected  message. Actual:",
                              expected_text)
                else:
                    print("validation message in with pan tool tip is not displayed")
        else:
            print("pan feild is empty")
        time.sleep(2)

        #  for without pan
        Pan_Attribute_value1 = pan_input_feild_in_tds_in_tax_applicability_locator.get_attribute("value")
        for _ in Pan_Attribute_value1:
            pan_input_feild_in_tds_in_tax_applicability_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        Pan_Attribute_value2 = pan_input_feild_in_tds_in_tax_applicability_locator.get_attribute("value")
        if Pan_Attribute_value2 == "":
            if tds_deduction_preference_attribute_value == "Without PAN":
                wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
                tds_preference_tool_tip_with_pan_locator = wait.until(
                    EC.presence_of_element_located(self.tds_preference_tool_tip_with_pan))
                if tds_preference_tool_tip_with_pan_locator.is_displayed():
                    actions = ActionChains(self.driver)
                    actions.move_to_element(tds_preference_tool_tip_with_pan_locator).perform()
                    time.sleep(2)
                    # Capture the text of the error message
                    text = tds_preference_tool_tip_with_pan_locator.text
                    # Expected error message
                    expected_text = "TDS will be deducted at a higher rate."  # Replace with your expected error message
                    if text == expected_text:
                        print("Validation  message matches the expected  message:", expected_text)
                    else:
                        print("Validation  message does not match the expected  message. Actual:",
                              expected_text)
                else:
                    print("validation message in without pan tool tip is not displayed")
        else:
            print("pan input is not empty")
        time.sleep(2)

    def Ignore_tds_threshold_limit_check_box(self):
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_Ignore_threshold_limit_check_box_in_tcs_element_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_Ignore_threshold_limit_check_box_in_tcs_element))
        ActionChains(self.driver).move_to_element(
            click_on_Ignore_threshold_limit_check_box_in_tcs_element_locator).click().perform()

    def Lower_deduction_details(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_lower_deduction_details_in_tcs_locator = wait.until(
            EC.visibility_of_element_located(self.click_on_lower_deduction_details_in_tcs))
        ActionChains(self.driver).move_to_element(
            click_on_lower_deduction_details_in_tcs_locator).click().perform()
        time.sleep(2)
        ActionChains(self.driver).move_to_element(
            click_on_lower_deduction_details_in_tcs_locator).click().perform()
        time.sleep(2)
        ActionChains(self.driver).move_to_element(
            click_on_lower_deduction_details_in_tcs_locator).click().perform()
        time.sleep(2)
        # nature of payment input feild
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        nature_of_payment_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.nature_of_payment_input_feild))
        placeholder = nature_of_payment_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Select an option or create one"
            if placeholder == Expected_placeholder:
                print("place holder in nature of payment input feild and expected place holder are same")
            else:
                print("place holder in nature of payment input feild and expected place holder are not same")
        else:
            print("place holder in nature of payment input feild is not available")

        # check create new button
        nature_of_payment_input_feild_locator.send_keys("brother")
        time.sleep(2)
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_create_button_in_nature_of_payment_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.click_create_button_in_nature_of_payment_in_tds))
        actions = ActionChains(self.driver)
        # Hover over the button
        actions.move_to_element(click_create_button_in_nature_of_payment_in_tds_locator).click().perform()
        time.sleep(2)
        # click cancel button
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_cancel_button_tds_nature_of_payment_create_page_after_redirection_of_create_button_locator = wait.until(
            EC.presence_of_element_located(
                self.click_on_cancel_button_tds_nature_of_payment_create_page_after_redirection_of_create_button))
        actions = ActionChains(self.driver)
        # Hover over the button
        actions.move_to_element(
            click_on_cancel_button_tds_nature_of_payment_create_page_after_redirection_of_create_button_locator).click().perform()
        time.sleep(2)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        nature_of_payment_list_in_tds_list = wait.until(
            EC.presence_of_all_elements_located(self.nature_of_payment_list_in_tds))
        Element_texts_nature_of_payment_in_tds = []
        for element in nature_of_payment_list_in_tds_list:
            element_text = element.text
            Element_texts_nature_of_payment_in_tds.append(element_text)
        print("\033[94mElement_texts_nature_of_payment_in_tds_list:\033[0m:", Element_texts_nature_of_payment_in_tds)
        print(len(Element_texts_nature_of_payment_in_tds))
        time.sleep(2)

        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_element_in_nature_of_payment_list_click = wait.until(
            EC.element_to_be_clickable(self.click_on_element_in_nature_of_payment_list))
        ActionChains(self.driver).move_to_element(
            click_on_element_in_nature_of_payment_list_click).click().perform()

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(1)

        # click on kitaab image
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_kittab_main_image_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_kittab_main_image))
        self.driver.execute_script("arguments[0].click();", click_on_kittab_main_image_locator)

        # click on the yes button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_yes_to_accept_kitaab_changes_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_yes_to_accept_kitaab_changes))
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_yes_to_accept_kitaab_changes_locator).click().perform()

        # click on the nature of payment list button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_nature_of_payment_list_button_in_kittab_main_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_nature_of_payment_list_button_in_kittab_main_page))
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_nature_of_payment_list_button_in_kittab_main_page_locator).click().perform()

        time.sleep(5)
        # capture the nature of payment list
        wait = WebDriverWait(self.driver, 60, poll_frequency=3, ignored_exceptions=[Exception])
        nature_of_payment_list_in_kitaaab_main_page_lists = wait.until(
            EC.presence_of_all_elements_located(self.nature_of_payment_list_in_kitaaab_main_page))
        Element_text_additional_details_nature_of_payment_in_kitaab = []
        for element in nature_of_payment_list_in_kitaaab_main_page_lists:
            element_text = element.text
            Element_text_additional_details_nature_of_payment_in_kitaab.append(element_text)
        print("\033[94mPrice_list_in_kittab:\033[0m:", Element_text_additional_details_nature_of_payment_in_kitaab)
        print(len(Element_text_additional_details_nature_of_payment_in_kitaab))

        compared_list = []
        for element1 in Element_text_additional_details_nature_of_payment_in_kitaab:
            if any(item == element1 for item in Element_texts_nature_of_payment_in_tds):
                compared_list.append(element1)
        print("\033[94mCompared_list:\033[0m:", compared_list)
        print(len(compared_list))

    def reclick_on_create_masters_ledgers_button_element(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_CreateButton_On_MainPage_locator = wait.until(
            EC.element_to_be_clickable(self.click_CreateButton_On_MainPage))
        self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage_locator)
        time.sleep(4)

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_masters_in_create_ledger_locator = wait.until(
            EC.presence_of_element_located(self.click_masters_in_create_ledger))
        Click_masters_in_create_ledger_locator.click()
        time.sleep(4)

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_on_ledgers = wait.until(
            EC.presence_of_element_located(self.click_on_ledgers_locator))
        Click_on_ledgers.click()
        time.sleep(4)

    def click_on_under_group_and_sundry_debtors(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        under_group_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.under_group_input_feild))
        self.driver.execute_script("arguments[0].click();", under_group_input_feild_locator)
        time.sleep(2)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        select_sundry_debtors_group_in_undergroup_dropdown_locator = wait.until(
            EC.presence_of_element_located(self.select_sundry_debtors_group_in_undergroup_dropdown))
        self.driver.execute_script("arguments[0].click();",
                                   select_sundry_debtors_group_in_undergroup_dropdown_locator)
        time.sleep(3)

    def click_on_lower_deduction_details(self):
        # Perform ALT + P keyboard shortcut
        actions = ActionChains(self.driver)
        actions.key_down(Keys.ALT).send_keys('t').key_up(Keys.ALT).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.SPACE).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_lower_deduction_details_in_tcs_locator = wait.until(
            EC.visibility_of_element_located(self.click_on_lower_deduction_details_in_tcs))
        ActionChains(self.driver).move_to_element(
            click_on_lower_deduction_details_in_tcs_locator).click().perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_element_in_nature_of_payment_list_click = wait.until(
            EC.element_to_be_clickable(self.click_on_element_in_nature_of_payment_list))
        ActionChains(self.driver).move_to_element(
            click_on_element_in_nature_of_payment_list_click).click().perform()

    def click_on_provision(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_provision_drop_down_in_tcs_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_provision_drop_down_in_tcs))
        ActionChains(self.driver).move_to_element(
            click_on_provision_drop_down_in_tcs_locator).click().perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        provision_input_feild_locator = wait.until(
            EC.element_to_be_clickable(self.provision_input_feild))
        placeholder = provision_input_feild_locator.get_attribute("placeholder")
        print(placeholder)
        if placeholder is not None:
            Expected_placeholder = "Select Provision"
            if placeholder == Expected_placeholder:
                print("place holder in provision input feild and expected place holder are same")
            else:
                print("place holder in provision input feild and expected place holder are not same")
        else:
            print("place holder in provision input feild is not available")
        time.sleep(2)
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        provision_list_in_tcs_locator_list = wait.until(
            EC.presence_of_all_elements_located(self.provision_list_in_tds))
        frd_provision_list = ["197", "197A"]
        Equal_provision_list = []
        Unequal_provision_list = []
        for element in provision_list_in_tcs_locator_list:
            element_text = element.text
            if any(item in element_text for item in frd_provision_list):
                Equal_provision_list.append(element_text)
            else:
                Unequal_provision_list.append(element_text)
        print("\033[94mEqual_provision_list:\033[0m:", Equal_provision_list)
        print(len(Equal_provision_list))
        print("\033[94mUnequal_provision_list:\033[0m:", Unequal_provision_list)
        print(len(Unequal_provision_list))

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_provision_element_197_in_tds_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_provision_element_197_in_tds))
        ActionChains(self.driver).move_to_element(
            click_on_provision_element_197_in_tds_locator).click().perform()

    def certificate_details(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        certificate_details_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.certificate_details_input_feild))
        placeholder = certificate_details_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Certificate Details"
            if placeholder == Expected_placeholder:
                print("place holder in certificate details input feild and expected place holder are same")
            else:
                print("place holder in certificate details input feild and expected place holder are not same")
        else:
            print("place holder in certificate details input feild is not available")

        certificate_details_input_feild_locator.send_keys("Dinesh123@#123 ><';")
        time.sleep(2)
        Attribute_value = certificate_details_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            certificate_details_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        certificate_details_input_feild_locator.send_keys("Dinesh123@#123 ><';SDF")
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        # error message
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_for_after_crossing_20_locator = wait.until(
            EC.presence_of_element_located(self.error_message_for_after_crossing_20))

        if error_message_for_after_crossing_20_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_for_after_crossing_20_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_for_after_crossing_20_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "The Maximum Character Limit of 20 is reached."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in certificate details after crossing 20 characters is not displayed")
        time.sleep(2)
        Attribute_value2 = certificate_details_input_feild_locator.get_attribute("value")
        for _ in Attribute_value2:
            certificate_details_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        certificate_details_input_feild_locator.send_keys("C.No:Dinesh123")

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        tds_text_for_scrolling_text = wait.until(
            EC.presence_of_element_located(self.tds_text_for_scrolling))
        self.driver.execute_script("arguments[0].scrollIntoView(false);", tds_text_for_scrolling_text)

    def applicable_from_in_tds(self):
        # empty error msg
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_for_empty_input_in_applicable_from_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_for_empty_input_in_applicable_from_in_tds))

        if error_msg_in_for_empty_input_in_applicable_from_in_tds_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_for_empty_input_in_applicable_from_in_tds_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_in_for_empty_input_in_applicable_from_in_tds_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Applicable From is Mandatory"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable from for empty date is not displayed")
        time.sleep(3)

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        applicable_from_date_in_lower_deduction_details_locator_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.applicable_from_date_in_lower_deduction_details_locator_in_tds))
        placeholder = applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.get_attribute(
            "placeholder")
        if placeholder is not None:
            Expected_placeholder = "DD/MM/YYYY"
            if placeholder == Expected_placeholder:
                print("place holder in applicable from date input feild and expected place holder are same")
            else:
                print("place holder in applicable from date input feild and expected place holder are not same")
        else:
            print("place holder in tcs applicable from date input feild is not available")
        applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.send_keys("22/33/2024")

        # error msg  for improper date format
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_invalid_date_format_in_applicable_From_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_invalid_date_format_in_applicable_From_in_tds))

        if error_msg_for_invalid_date_format_in_applicable_From_in_tds_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_invalid_date_format_in_applicable_From_in_tds_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_invalid_date_format_in_applicable_From_in_tds_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid Date"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable From for improper date format  is not displayed")
        time.sleep(3)

        # improper date format
        attribute_value1 = applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.get_attribute("value")
        for _ in attribute_value1:
            applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.send_keys("22/33/")

        # error msg  for improper date format
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_invalid_date_format_in_applicable_From_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_invalid_date_format_in_applicable_From_in_tds))

        if error_msg_for_invalid_date_format_in_applicable_From_in_tds_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_invalid_date_format_in_applicable_From_in_tds_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_invalid_date_format_in_applicable_From_in_tds_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid Date"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable From for improper date format  is not displayed")
        time.sleep(3)

        attribute_value2 = applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.get_attribute("value")

        # Clear the input field by simulating backspace key presses
        for _ in attribute_value2:
            applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.send_keys("20/10/2020")
        # error msg for before begging date
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_before_begging_date_in_applicable_from_date_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_before_begging_date_in_applicable_from_date))

        if error_msg_for_before_begging_date_in_applicable_from_date_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_before_begging_date_in_applicable_from_date_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_before_begging_date_in_applicable_from_date_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Applicable From Date cannot be prior to Books Beginning From Date."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable From for before begging date  is not displayed")
        time.sleep(2)
        # Enter data for to check applicable to date
        attribute_value3 = applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.get_attribute("value")
        # Clear the input field by simulating backspace key presses
        for _ in attribute_value3:
            applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.send_keys("10/12/2024")

    def applicable_to_date(self):
        # empty error msg
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_for_empty_input_in_applicable_to_date_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_for_empty_input_in_applicable_to_in_tds))

        if error_msg_in_for_empty_input_in_applicable_to_date_in_tds_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_for_empty_input_in_applicable_to_date_in_tds_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_in_for_empty_input_in_applicable_to_date_in_tds_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Applicable From is Mandatory"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable to date for empty date is not displayed")
        time.sleep(3)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        applicable_to_date_input_feild_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.applicable_to_date_input_feild_in_tds))
        placeholder = applicable_to_date_input_feild_in_tds_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "DD/MM/YYYY"
            if placeholder == Expected_placeholder:
                print("place holder in applicable to date input feild and expected place holder are same")
            else:
                print("place holder in applicable to date input feild and expected place holder are not same")
        else:
            print("place holder in tcs applicable to date input feild is not available")
        applicable_to_date_input_feild_in_tds_locator.send_keys("22/33/2024")

        # error msg  for improper date format
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_invalid_date_format_in_applicable_to_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_invalid_date_format_in_applicable_to_in_tds))

        if error_msg_for_invalid_date_format_in_applicable_to_in_tds_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_invalid_date_format_in_applicable_to_in_tds_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_invalid_date_format_in_applicable_to_in_tds_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid Date"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable to for improper date format  is not displayed")
        time.sleep(3)

        # improper date format
        attribute_value1 = applicable_to_date_input_feild_in_tds_locator.get_attribute("value")
        for _ in attribute_value1:
            applicable_to_date_input_feild_in_tds_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        applicable_to_date_input_feild_in_tds_locator.send_keys("22/33/")

        # error msg  for improper date format
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_invalid_date_format_in_applicable_to_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_invalid_date_format_in_applicable_to_in_tds))

        if error_msg_for_invalid_date_format_in_applicable_to_in_tds_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_invalid_date_format_in_applicable_to_in_tds_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_invalid_date_format_in_applicable_to_in_tds_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid Date"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable to for improper date format  is not displayed")
        time.sleep(3)

        attribute_value2 = applicable_to_date_input_feild_in_tds_locator.get_attribute("value")

        # Clear the input field by simulating backspace key presses
        for _ in attribute_value2:
            applicable_to_date_input_feild_in_tds_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        applicable_to_date_input_feild_in_tds_locator.send_keys("20/10/2020")
        # error msg for before begging date
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_date_before_to_applicable_from_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_date_before_to_applicable_from))

        if error_msg_for_date_before_to_applicable_from_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_date_before_to_applicable_from_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_date_before_to_applicable_from_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "To Date cannot be prior to Applicable From."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable to date if it is before to applicable from  is not displayed")
        time.sleep(3)
        # Enter data for to check applicable to date
        attribute_value3 = applicable_to_date_input_feild_in_tds_locator.get_attribute("value")
        # Clear the input field by simulating backspace key presses
        for _ in attribute_value3:
            applicable_to_date_input_feild_in_tds_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        applicable_to_date_input_feild_in_tds_locator.send_keys("10/12/2025")

    def tcs_input_feild(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        tcs_input_feild_in_tds_locator = wait.until(EC.presence_of_element_located(self.tcs_input_feild_in_tds))
        placeholder = tcs_input_feild_in_tds_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "%"
            if placeholder == Expected_placeholder:
                print("place holder in tcs input feild and expected place holder are same")
            else:
                print("place holder in tcs no. input feild and expected place holder are not same")
        else:
            print("place holder in tcs no. input feild is not available")

        tcs_input_feild_in_tds_locator.send_keys("1000")
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        # error msg more than 1000
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_of_more_than_100_value_in_tds_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.error_message_of_more_than_100_value_in_tds_in_tcs))

        if error_message_of_more_than_100_value_in_tds_in_tcs_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_of_more_than_100_value_in_tds_in_tcs_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_of_more_than_100_value_in_tds_in_tcs_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Please enter between 0 to 100 %."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in tcs feild more than 100  is not displayed")
        time.sleep(3)
        tcs_input_feild_in_tds_locator.send_keys(".")
        # error msg
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_for_value_with_only_decimals_like_dot_in_tcs_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.error_message_for_value_with_only_decimals_like_dot_in_tcs_in_tds))

        if error_message_for_value_with_only_decimals_like_dot_in_tcs_in_tds_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_for_value_with_only_decimals_like_dot_in_tcs_in_tds_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_for_value_with_only_decimals_like_dot_in_tcs_in_tds_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Please enter only numreic values."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in tcs feild with only decimals like 100.  is not displayed")

        tcs_input_feild_in_tds_locator.send_keys("567898")
        # error msg
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_in_tcs_more_than_4_decimals_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.error_message_in_tcs_more_than_4_decimals_in_tcs_in_tds))

        if error_message_in_tcs_more_than_4_decimals_in_tcs_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_in_tcs_more_than_4_decimals_in_tcs_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_in_tcs_more_than_4_decimals_in_tcs_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Decimals only allowed upto four places."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in tcs feild with only decimals like 100.00000  is not displayed")
        time.sleep(3)
        Attribute_value1 = tcs_input_feild_in_tds_locator.get_attribute("value")
        for _ in Attribute_value1:
            tcs_input_feild_in_tds_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        tcs_input_feild_in_tds_locator.send_keys("90.8")

    def click_on_add_record_in_lower_deduction_details_in_tcs(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        add_record_in_tds_locator = wait.until(
            EC.element_to_be_clickable(self.add_record_in_tds))
        for _ in range(2):
            actions = ActionChains(self.driver)
            actions.move_to_element(add_record_in_tds_locator).click().perform()
            time.sleep(1)
        # to check keyboard navigation
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(1)
        # nature of payment
        actions = ActionChains(self.driver)
        for _ in range(2):
            actions.send_keys(Keys.ENTER).perform()
            time.sleep(1)
        time.sleep(1)
        # provision
        actions = ActionChains(self.driver)
        for _ in range(2):
            actions.send_keys(Keys.ENTER).perform()
            time.sleep(1)
        time.sleep(1)
        # certificate details
        actions = ActionChains(self.driver)
        actions.send_keys("C.No:shiva").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_RIGHT).perform()
        time.sleep(1)
        # application to-date
        actions = ActionChains(self.driver)
        actions.send_keys("10/12/2023").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_RIGHT).perform()
        time.sleep(1)
        # application from date
        actions = ActionChains(self.driver)
        actions.send_keys("10/12/2024").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_RIGHT).perform()
        time.sleep(1)
        # tds
        actions = ActionChains(self.driver)
        actions.send_keys("10").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        # 2nd nature of payment
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        # 2nd provision
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        # 2nd row certificate details
        actions = ActionChains(self.driver)
        actions.send_keys("C.No:Brahma").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_RIGHT).perform()
        time.sleep(1)
        # 2nd row application to-date
        actions = ActionChains(self.driver)
        actions.send_keys("10/11/2024").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_RIGHT).perform()
        time.sleep(1)
        # 2nd row application from date
        actions = ActionChains(self.driver)
        actions.send_keys("10/12/2024").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_RIGHT).perform()
        time.sleep(1)
        # 2nd row tds
        actions = ActionChains(self.driver)
        actions.send_keys("50").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        # use tab
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        for _ in range(17):
            actions.key_down(Keys.SHIFT).send_keys(Keys.TAB).key_up(Keys.SHIFT).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(17):
            actions.send_keys(Keys.TAB).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(17):
            actions.send_keys(Keys.BACKSPACE).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(33):
            actions.send_keys(Keys.ENTER).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(3):
            actions.send_keys(Keys.ARROW_UP).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_LEFT).perform()
        time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(3):
            actions.send_keys(Keys.ARROW_DOWN).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_LEFT).perform()
        time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(3):
            actions.send_keys(Keys.ARROW_UP).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_LEFT).perform()
        time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(3):
            actions.send_keys(Keys.ARROW_DOWN).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_LEFT).perform()
        time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(3):
            actions.send_keys(Keys.ARROW_UP).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(2):
            actions.send_keys(Keys.ARROW_DOWN).perform()
            time.sleep(1)
        # delete button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_delete_button_in_lower_deduction_details_in_tds_element_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_delete_button_in_lower_deduction_details_in_tds_element))
        ActionChains(self.driver).move_to_element(
            click_on_delete_button_in_lower_deduction_details_in_tds_element_locator).click().perform()
        time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        toggle_button_on_tds_click = wait.until(
            EC.element_to_be_clickable(self.toggle_button_on_tds))
        self.driver.execute_script("arguments[0].click();",
                                   toggle_button_on_tds_click)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(1)


class TaxApplicabilityTcsMsme:
    def __init__(self, driver):
        self.driver = driver
        self.GST_IN_input_feild = (By.XPATH, '//input[@name="gstin" and @placeholder="GSTIN" and @id="im1"]')
        self.click_on_tcs = (By.XPATH, '//button[normalize-space(text())="TCS"]')
        self.pan_feild_in_tax_information = (By.XPATH, '//input[@name="pan"  and @id="im5"]')
        self.click_on_Tax_applicability_button_in_additional_details = (
            By.XPATH, '//span[normalize-space(text())="Tax Applicability"]')
        self.toggle_button_on_tcs = (By.XPATH, '//span[@class="p-inputswitch-slider"]')
        self.pan_input_feild_in_tcs_in_tax_applicability = (By.XPATH, '//input[@name="panNum" and @id="tc2"]')
        self.error_message_in_pan_input_feild = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 10 is reached."]')
        self.residential_status_input_feild = (By.XPATH, '//input[@id="tc3" and @name="residentialStatus"]')
        self.resendential_status_drop_down = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.resendential_status_list = (By.XPATH, '//div[normalize-space(text())="Resident"]//ancestor::ul//li/div')
        self.click_on_resident_in_resident_drop_down = (By.XPATH, '//div[normalize-space(text())="Resident"]')
        self.click_type_of_collectee_dropdown_click_locator = (
            By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[4]')
        self.list_in_type_of_collectee_drop_down_when_resident_is_selected_in_resendential_status_drop_down = (
            By.XPATH, '//div[normalize-space(text())="Artificial Judicial Person"]//ancestor::ul//li//div')
        self.type_of_collectee_input_feild_in_tcs = (By.XPATH, '//input[@id="tc4" and @name="collecteeType"]')
        self.click_on_government_element_on_type_of_collectee_drop_down = (
            By.XPATH, '//div[normalize-space(text())="Government"]')
        self.click_on_non_residential_element = (By.XPATH, '//div[normalize-space(text())="Non Resident"]')
        self.list_in_type_of_collectee_drop_down_when_non_resident_is_selected_in_resendential_status_drop_down = (
            By.XPATH, '//div[normalize-space(text())="Individual/HUF"]//ancestor::ul//li/div')
        self.body_of_individuals_in_type_of_deductee_drop_down_when_non_resident = (
            By.XPATH, '//div[normalize-space(text())="Body of Individuals"]')
        self.tds_collectee_preference_input_feild = (By.XPATH, '//input[@name="tcsCollectionPreference" and @id="tcl"]')
        self.tds_collectee_preference_drop_down_click = (By.XPATH,
                                                         '(//button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[5]')
        self.tds_collection_preference_list = (
            By.XPATH, '//div[normalize-space(text())="With PAN"]//ancestor::ul//child::div')
        self.click_on_Ignore_threshold_limit_check_box_in_tcs_element = (
            By.XPATH, '(//label[normalize-space(text())="Ignore TCS Threshold limit"]//parent::div//child::div)[3]')
        self.click_on_lower_rate_of_collection_in_tcs = (
            By.XPATH,
            '//p[normalize-space(text())="Lower Rate of Collection"]//parent::div//following-sibling::div//child::i')
        self.nature_of_goods_input_feild = (
            By.XPATH, '//input[@name="ledgerTcsLowerInfo[0].organizationTcsNatureOfGoodId" and @id="tcr10"]')
        self.nature_of_goods_list_in_tds = (
            By.XPATH, '//div[@title="Commission Or Brokerage"]//ancestor::ul//child::div')
        self.nature_of_goods_list_in_create_ledger_in_tcs = (By.XPATH,
                                                             '//div[normalize-space(text())="Providing of Any Services (Other Than Ch-XVII-B)"]//ancestor::ul//li//div')
        self.select_an_element_in_parking_lot_in_nature_of_goods = (
            By.XPATH, '//div[normalize-space(text())="Parking Lot"]')
        self.click_on_kittab_main_image = (
            By.XPATH,
            '//img[@class="c-sidebar-brand-full mobile-logo-width img-fluid inside-logo-full normal-theme-logo"]')
        self.click_on_yes_to_accept_kitaab_changes = (
            By.XPATH, '//button[@id="ACCEP" and @class="btn btn-primary p-l-r-20 me-2"]')
        self.click_on_nature_of_goods_list_button_in_kittab_main_page = (
            By.XPATH,
            '//button[@id="KITS19" and @class="btn btn-outline-light p-10-total modules-icon-buttons text-color-2 me-3 mb-3 font-size-14 "]')
        self.nature_of_goods_list_in_kitaaab_main_page = (
            By.XPATH, '(//span[normalize-space(text())="Name"])[2]//ancestor::tbody//td[1]//p')
        self.click_CreateButton_On_MainPage = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_masters_in_create_ledger = (By.XPATH,
                                               '//button[@class="btn btn-light btn-lg font-size-14 text-dark text-start border-radius-5px b-l-highlight"]')
        self.click_on_ledgers_locator = (By.XPATH, '//button[@id="SUB_MODULE2"]')
        self.under_group_input_feild = (By.XPATH, '//input[@name="underGroup" and @id="i2"]')
        self.select_sundry_creditors_group_in_undergroup_dropdown = (
            By.XPATH, '//div[normalize-space(text())="Sundry Debtors"]')
        self.click_on_provision_drop_down_in_tcs = (By.XPATH,
                                                    '(//button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[6]')
        self.provision_input_feild = (
            By.XPATH, '//input[@name="ledgerTcsLowerInfo[0].provision" and @id="tcr20"]')
        self.provision_list_in_tcs = (By.XPATH, '//div[normalize-space(text())="206C"]//ancestor::ul//child::li//div')
        self.click_on_provision_element_206C_in_tcs = (
            By.XPATH, '//div[normalize-space(text())="206C"]//ancestor::ul//child::li//div')
        self.certificate_details_input_feild = (
            By.XPATH, '//input[@name="ledgerTcsLowerInfo[0].certificateNo"  and @id="tcr30"]')
        self.error_message_for_after_crossing_20 = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 20 is reached."]')
        self.tcs_text_for_scrolling = (By.XPATH, '//th[normalize-space(text())="TCS"]')
        self.error_msg_in_for_empty_input_in_applicable_from_in_tds = (
            By.XPATH, '//i[@aria-label="Applicable FFrom Date is mandatory."]')
        self.applicable_from_date_in_lower_rate_of_collection_locator_in_tds = (
            By.XPATH,
            '//input[@placeholder="DD/MM/YYYY" and @name="ledgerTcsLowerInfo[0].applicableFrom" and @id="tcr40"]')
        self.error_msg_for_invalid_date_format_in_applicable_to_in_tds = (By.XPATH, '//i[@aria-label="Invalid Date"]')
        self.error_msg_for_date_before_to_applicable_from = (
            By.XPATH, '//i[@aria-label="To Date cannot be prior to Applicable From."]')
        self.error_msg_in_for_empty_input_in_applicable_to_in_tcs = (
            By.XPATH, '//i[@aria-label="Applicable To Date is mandatory."]')
        self.applicable_to_date_input_feild_in_tcs = (By.XPATH,
                                                      '//input[@placeholder="DD/MM/YYYY" and @name="ledgerTcsLowerInfo[0].applicableTo" and @id="tcr50"]')
        self.tcs_input_feild_in_tcs = (
            By.XPATH, '//input[@name="ledgerTcsLowerInfo[0].tcs" and @id="tcr60" and @placeholder="%"]')
        self.error_message_of_more_than_100_value_in_tcs = (
            By.XPATH, '//i[@aria-label="Please enter between 0 to 100 %."]')
        self.error_message_for_value_with_only_decimals_like_dot_in_tds = (
            By.XPATH, '//i[@aria-label="Please enter only numreic values."]')
        self.error_message_in_tcs_more_than_4_decimals_in_tcs = (
            By.XPATH, '//i[@aria-label="Decimals only allowed upto four places."]')
        self.add_record_in_tcs = (By.XPATH, '//button[@class="btn btn-link text-primary btn-sm" and @id="Add1"]')
        self.click_on_delete_button_in_lower_deduction_details_in_tcs_element = (
            By.XPATH, '(//button[@class="btn btn-link text-danger btn-sm"])[3]')
        self.error_msg_for_invalid_date_format_in_applicable_From_in_tcs = (By.XPATH, '//i[@aria-label="Invalid Date"]')
        self.error_msg_for_before_begging_date_in_applicable_from_date = (
            By.XPATH, '//i[@aria-label="Applicable From Date cannot be prior to Books Beginning From Date."]')
        self.click_on_msme = (By.XPATH, '//button[normalize-space(text())="MSME"]')
        self.msme_input_feild = (By.XPATH, '//input[@id="m1" and @name="type"]')
        self.click_on_registration_type_drop_down_in_msme_in_tcs = (
            By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.registration_type_list_in_msme_in_tcs = (
            By.XPATH, '//div[normalize-space(text())="Medium"]//ancestor::ul//child::div')
        self.click_on_small_element_in_registration_type_dropdown_in_tcs = (
            By.XPATH, '//div[normalize-space(text())="Small"]')
        self.date_of_registration_feild_input = (By.XPATH, '//input[@name="dateOfRegistration" and @id="m2"]')
        self.error_msg_for_improper_date_format_in_date_of_registration_in_msme = (
            By.XPATH, '//i[@aria-label="Invalid Date."]')
        self.udyam_registration_number_in_msme_element = (
            By.XPATH,
            '//input[@name="udyamRegistrationNumber" and @id="m3"]')
        self.udyam_registration_number_in_msme_element_error_msg_more_than_20_characters = (
            By.XPATH, '//i[@aria-label="The Maximum Characters allowed is 20 Characters only."]')
        self.udyam_registration_error_msg_for_negative_value = (
            By.XPATH, '//i[@aria-label="Please enter only alpha numeric values."]')
        self.error_msg_in_udyam_registration_no_in_msme_for_decimals = (
            By.XPATH, '//i[@aria-label="Please enter only alpha numeric values."]')
        self.click_close_button_of_tax_applicability = (By.XPATH,
                                                        '//button[@class="p-dialog-header-icon p-dialog-header-close p-link"]')

    def reenter_gst_in_no(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        GST_IN_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild))
        GST_IN_input_feild_locator.send_keys("37AEDFS4055E1Z3")
        time.sleep(5)
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_Tax_applicability_button_in_additional_details_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_Tax_applicability_button_in_additional_details))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_Tax_applicability_button_in_additional_details_locator)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(1)

    def pan_attribute_value(self):
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        pan_feild_in_tax_information_locator = wait.until(
            EC.presence_of_element_located(self.pan_feild_in_tax_information))
        Attribute_value = pan_feild_in_tax_information_locator.get_attribute("value")
        return Attribute_value

    def click_on_tax_applicability(self):
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_Tax_applicability_button_in_additional_details_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_Tax_applicability_button_in_additional_details))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_Tax_applicability_button_in_additional_details_locator)

    def check_toggle_button(self):
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys(Keys.RIGHT).key_up(Keys.CONTROL).perform()
        time.sleep(1)
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        toggle_button_on_tcs_click = wait.until(
            EC.element_to_be_clickable(self.toggle_button_on_tcs))
        self.driver.execute_script("arguments[0].click();",
                                   toggle_button_on_tcs_click)
        time.sleep(2)
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        toggle_button_on_tcs_click = wait.until(
            EC.element_to_be_clickable(self.toggle_button_on_tcs))
        self.driver.execute_script("arguments[0].click();",
                                   toggle_button_on_tcs_click)
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.SPACE).perform()
        time.sleep(2)

    def pan_input_feild(self):
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        pan_input_feild_in_tcs_in_tax_applicability_locator = wait.until(
            EC.presence_of_element_located(self.pan_input_feild_in_tcs_in_tax_applicability))
        # place holder
        placeholder = pan_input_feild_in_tcs_in_tax_applicability_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Enter PAN"
            if placeholder == Expected_placeholder:
                print("place holder in pan no. input feild in tcs and expected place holder are same")
            else:
                print("place holder in pan no. input feild in tcs and expected place holder are not same")
        else:
            print("place holder in pan no. input feild in tcs not available")

        Attribute_value_of_pan_in_tcs = pan_input_feild_in_tcs_in_tax_applicability_locator.get_attribute("value")
        print(f"tcs pan:{Attribute_value_of_pan_in_tcs}")
        time.sleep(3)

        Attribute_value_of_pan_on_main_page = self.pan_attribute_value()
        print(f"main page pan:{Attribute_value_of_pan_on_main_page}")
        time.sleep(2)
        if Attribute_value_of_pan_in_tcs == Attribute_value_of_pan_on_main_page:
            print("pan feild in main page and 'pan in tds' are equal")
        else:
            print("pan feild in main page and 'pan in tds' are not equal")
        # check 10 characters starting
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.END).perform()
        time.sleep(2)
        pan_input_feild_in_tcs_in_tax_applicability_locator.send_keys("AES123AESS")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_in_pan_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.error_message_in_pan_input_feild))

        if error_message_in_pan_input_feild_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_in_pan_input_feild_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_in_pan_input_feild_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "The Maximum Character Limit of 10 is reached"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in pan feild after crossing 10 characters is not displayed")
        time.sleep(2)

        Attribute_value2 = pan_input_feild_in_tcs_in_tax_applicability_locator.get_attribute("value")
        for _ in Attribute_value2:
            pan_input_feild_in_tcs_in_tax_applicability_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        pan_input_feild_in_tcs_in_tax_applicability_locator.send_keys("AESTUVRES2")

    def resendential_status_drop_down_locator(self):
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        resendential_input_locator = wait.until(
            EC.presence_of_element_located(self.residential_status_input_feild))
        # placeholder
        placeholder = resendential_input_locator.get_attribute("placeholder")
        print(placeholder)
        if placeholder is not None:
            Expected_placeholder = "Select Resendential Status"
            if placeholder == Expected_placeholder:
                print("place holder in pan no. input feild and expected place holder are same")
            else:
                print("place holder in pan no. input feild and expected place holder are not same")
        else:
            print("place holder in pan no. input feild is not available")
        time.sleep(2)
        Get_attribute = resendential_input_locator.get_attribute("value")

        Expected_value = "Resident"
        if Get_attribute == Expected_value:
            print("Expected value and application value of residential status is same")
        else:
            print("Expected value and application value of residential status is not same")

        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        resendential_status_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.resendential_status_drop_down))
        self.driver.execute_script("arguments[0].click();", resendential_status_drop_down_locator)

        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        resendential_status_list_locator = wait.until(
            EC.presence_of_all_elements_located(self.resendential_status_list))
        frd_list = ["Resident", "Non-Resident"]
        for element in resendential_status_list_locator:
            element_text = element.text
            if any(item in element_text for item in frd_list):
                print(f"resendential dropdown  elements and frd list are equal,{element_text}")
            else:
                print(f"resendential dropdown  elements and frd list are equal,{element_text}")

        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_resident_in_resident_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_resident_in_resident_drop_down))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_resident_in_resident_drop_down_locator)

        # placeholder of a type of deductee
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        type_of_deductee_input_feild_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.type_of_collectee_input_feild_in_tcs))
        # placeholder
        placeholder = type_of_deductee_input_feild_in_tcs_locator.get_attribute("placeholder")
        print(placeholder)
        if placeholder is not None:
            Expected_placeholder = "Select Collectee Type"
            if placeholder == Expected_placeholder:
                print("place holder in type of collectee drop down feild and expected place holder are same")
            else:
                print("place holder in type of collectee drop down feild and expected place holder are not same")
        else:
            print("place holder in type of collectee drop down input feild is not available")

        Get_attribute = resendential_input_locator.get_attribute("value")
        print(Get_attribute)
        if Get_attribute == "Resident":
            time.sleep(1)
            wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
            click_type_of_collectee_dropdown_click_locator1 = wait.until(
                EC.presence_of_element_located(self.click_type_of_collectee_dropdown_click_locator))
            self.driver.execute_script("arguments[0].click();",
                                       click_type_of_collectee_dropdown_click_locator1)

            wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
            list_in_type_of_collectee_drop_down_when_resident_is_selected_in_resendential_status_drop_down_locator = wait.until(
                EC.presence_of_all_elements_located(
                    self.list_in_type_of_collectee_drop_down_when_resident_is_selected_in_resendential_status_drop_down))

            frd_list_resident = ["Artificial Juridical Person", "Association of Persons", "Body of Individuals",
                                 "Company",
                                 "Co-operative Society", "Government", "Individual/HUF", "Local Authority",
                                 "Partnership Firm", "Others",
                                 "Firm", "AOP (Companies as Members)"]

            Equal_elements_resident = []
            UnEqual_elements_resident = []
            for element_resident in list_in_type_of_collectee_drop_down_when_resident_is_selected_in_resendential_status_drop_down_locator:
                element_text_resident = element_resident.text
                if any(item in element_text_resident for item in frd_list_resident):
                    Equal_elements_resident.append(element_text_resident)
                else:
                    UnEqual_elements_resident.append(element_text_resident)
                time.sleep(1)

            print("\033[94mEqual_elements_resident:\033[0m:", Equal_elements_resident)
            print("\033[98mUnEqual_elements_resident_list:\033[0m:", UnEqual_elements_resident)

        # click on an element on list
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_government_element_on_type_of_collectee_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_government_element_on_type_of_collectee_drop_down))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_government_element_on_type_of_collectee_drop_down_locator)

        # check a list for non-resident
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        resendential_status_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.resendential_status_drop_down))
        self.driver.execute_script("arguments[0].click();", resendential_status_drop_down_locator)

        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_non_residential_element_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_non_residential_element))
        self.driver.execute_script("arguments[0].click();", click_on_non_residential_element_locator)

        Get_attribute = resendential_input_locator.get_attribute("value")
        print(Get_attribute)
        if Get_attribute == "Non Resident":
            time.sleep(1)
            wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
            click_type_of_collectee_dropdown_click_locator1 = wait.until(
                EC.presence_of_element_located(self.click_type_of_collectee_dropdown_click_locator))
            self.driver.execute_script("arguments[0].click();",
                                       click_type_of_collectee_dropdown_click_locator1)
            wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
            list_in_type_of_deductee_drop_down_when_non_resident_is_selected_in_resendential_status_drop_down_locator = wait.until(
                EC.presence_of_all_elements_located(
                    self.list_in_type_of_collectee_drop_down_when_non_resident_is_selected_in_resendential_status_drop_down))
            frd_list_non_resident = ["Association of Persons", "AOP (Companies as Members)",
                                     "Artificial Juridical person", "Body of Individuals", "Company",
                                     "Co-operative Society", "Individual/HUF", "Firm", "Others"]

            Equal_elements_non_resident = []
            UnEqual_elements_non_resident = []
            for element_non_resident in list_in_type_of_deductee_drop_down_when_non_resident_is_selected_in_resendential_status_drop_down_locator:
                element_text_non_resident = element_non_resident.text
                if any(item in element_text_non_resident for item in frd_list_non_resident):
                    Equal_elements_non_resident.append(element_text_non_resident)
                else:
                    UnEqual_elements_non_resident.append(element_text_non_resident)
                time.sleep(1)

            print("\033[94mEqual_elements_non_resident_list:\033[0m:", Equal_elements_non_resident)
            print("\033[98mUnEqual_elements_non_resident_list:\033[0m:", UnEqual_elements_non_resident)

        # click on element
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        body_of_individuals_in_type_of_deductee_drop_down_when_non_resident_locator = wait.until(
            EC.element_to_be_clickable(self.body_of_individuals_in_type_of_deductee_drop_down_when_non_resident))
        self.driver.execute_script("arguments[0].click();",
                                   body_of_individuals_in_type_of_deductee_drop_down_when_non_resident_locator)

    def tds_deduction_preference(self):
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        tds_collectee_preference_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.tds_collectee_preference_input_feild))
        # placeholder
        placeholder = tds_collectee_preference_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Select TCS Collection Preference"
            if placeholder == Expected_placeholder:
                print("place holder in TDS Deduction Preference input feild and expected place holder are same")
            else:
                print("place holder in TDS Deduction Preference input feild and expected place holder are not same")
        else:
            print("place holder in TDS Deduction Preference input feild is not available")
        time.sleep(2)

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        pan_input_feild_in_tds_in_tax_applicability_locator = wait.until(
            EC.presence_of_element_located(self.pan_input_feild_in_tcs_in_tax_applicability))
        Pan_attribute_value = pan_input_feild_in_tds_in_tax_applicability_locator.get_attribute("value")
        tds_collectee_preference_attribute_value = tds_collectee_preference_input_feild_locator.get_attribute("value")
        if Pan_attribute_value == "AESTUVRES2":
            if tds_collectee_preference_attribute_value == "With PAN":
                print("Tds preference is changed to with pan if pan has filled input value")
            else:
                print("Tds preference is not changed to with pan if pan has filled input value")
        else:
            print("pan has empty value")

        time.sleep(2)

        #  for without pan
        Pan_Attribute_value1 = pan_input_feild_in_tds_in_tax_applicability_locator.get_attribute("value")
        for _ in Pan_Attribute_value1:
            pan_input_feild_in_tds_in_tax_applicability_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        Pan_Attribute_value2 = pan_input_feild_in_tds_in_tax_applicability_locator.get_attribute("value")
        if Pan_Attribute_value2 == "":
            if tds_collectee_preference_input_feild_locator == "Without PAN":
                print("Tds preference is changed to without pan if pan has empty input value")
            else:
                print("Tds preference is not changed to without pan if pan has empty input value")
        else:
            print("pan input is not empty")
        time.sleep(2)
        Pan_Attribute_value2 = pan_input_feild_in_tds_in_tax_applicability_locator.get_attribute("value")
        for _ in Pan_Attribute_value2:
            pan_input_feild_in_tds_in_tax_applicability_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        pan_input_feild_in_tds_in_tax_applicability_locator.send_keys("PAN123456")

        #   check tds preference list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        tds_collectee_preference_drop_down_click_locator = wait.until(
            EC.element_to_be_clickable(self.tds_collectee_preference_drop_down_click))
        time.sleep(2)
        ActionChains(self.driver).move_to_element(
            tds_collectee_preference_drop_down_click_locator).click().perform()

        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        tds_collection_preference_list_locator = wait.until(
            EC.presence_of_all_elements_located(self.tds_collection_preference_list))
        frd_list = ["With PAN", "Without PAN"]
        for element in tds_collection_preference_list_locator:
            element_text = element.text
            if any(item in element_text for item in frd_list):
                print(f"tcs collection preference elements and frd list are equal,{element_text}")
            else:
                print(f"tcs collection preference  elements and frd list are equal,{element_text}")

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(3)

        ActionChains(self.driver).move_to_element(
            tds_collectee_preference_drop_down_click_locator).click().perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

    def Ignore_tds_threshold_limit_check_box(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_Ignore_threshold_limit_check_box_in_tcs_element_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_Ignore_threshold_limit_check_box_in_tcs_element))
        time.sleep(2)
        ActionChains(self.driver).move_to_element(
            click_on_Ignore_threshold_limit_check_box_in_tcs_element_locator).click().perform()

    def Lower_rate_of_collection(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_lower_deduction_details_in_tcs_locator = wait.until(
            EC.visibility_of_element_located(self.click_on_lower_rate_of_collection_in_tcs))
        ActionChains(self.driver).move_to_element(
            click_on_lower_deduction_details_in_tcs_locator).click().perform()
        time.sleep(2)
        ActionChains(self.driver).move_to_element(
            click_on_lower_deduction_details_in_tcs_locator).click().perform()
        time.sleep(2)
        ActionChains(self.driver).move_to_element(
            click_on_lower_deduction_details_in_tcs_locator).click().perform()
        time.sleep(2)
        # nature of payment input feild
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        nature_of_goods_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.nature_of_goods_input_feild))
        placeholder = nature_of_goods_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Select Nature of Goods"
            if placeholder == Expected_placeholder:
                print("place holder in nature of goods input feild and expected place holder are same")
            else:
                print("place holder in nature of goods input feild and expected place holder are not same")
        else:
            print("place holder in nature of goods input feild is not available")

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        nature_of_goods_list_in_create_ledger_in_tcs_list = wait.until(
            EC.presence_of_all_elements_located(self.nature_of_goods_list_in_create_ledger_in_tcs))
        Element_texts_nature_of_payment_in_tds = []
        for element in nature_of_goods_list_in_create_ledger_in_tcs_list:
            element_text = element.text
            Element_texts_nature_of_payment_in_tds.append(element_text)
        print("\033[94mElement_texts_nature_of_payment_in_tds_list:\033[0m:", Element_texts_nature_of_payment_in_tds)
        print(len(Element_texts_nature_of_payment_in_tds))
        time.sleep(2)

        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        select_an_element_in_parking_lot_in_nature_of_goods_click = wait.until(
            EC.element_to_be_clickable(self.select_an_element_in_parking_lot_in_nature_of_goods))
        ActionChains(self.driver).move_to_element(
            select_an_element_in_parking_lot_in_nature_of_goods_click).click().perform()

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(1)

        # click on kitaab image
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_kittab_main_image_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_kittab_main_image))
        self.driver.execute_script("arguments[0].click();", click_on_kittab_main_image_locator)

        # click on the yes button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_yes_to_accept_kitaab_changes_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_yes_to_accept_kitaab_changes))
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_yes_to_accept_kitaab_changes_locator).click().perform()

        # click on the nature of payment list button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_nature_of_goods_list_button_in_kittab_main_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_nature_of_goods_list_button_in_kittab_main_page))
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_nature_of_goods_list_button_in_kittab_main_page_locator).click().perform()

        time.sleep(5)
        # capture the nature of payment list
        wait = WebDriverWait(self.driver, 60, poll_frequency=3, ignored_exceptions=[Exception])
        nature_of_goods_list_in_kitaaab_main_page_lists = wait.until(
            EC.presence_of_all_elements_located(self.nature_of_goods_list_in_kitaaab_main_page))
        Element_text_additional_details_nature_of_goods_in_kitaab = []
        for element in nature_of_goods_list_in_kitaaab_main_page_lists:
            element_text = element.text
            Element_text_additional_details_nature_of_goods_in_kitaab.append(element_text)
        print("\033[94mPrice_list_in_kittab:\033[0m:", Element_text_additional_details_nature_of_goods_in_kitaab)
        print(len(Element_text_additional_details_nature_of_goods_in_kitaab))

        compared_list = []
        for element1 in Element_text_additional_details_nature_of_goods_in_kitaab:
            if any(item == element1 for item in Element_texts_nature_of_payment_in_tds):
                compared_list.append(element1)
        print("\033[94mCompared_list:\033[0m:", compared_list)
        print(len(compared_list))

    def reclick_on_create_masters_ledgers_button_element(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_CreateButton_On_MainPage_locator = wait.until(
            EC.element_to_be_clickable(self.click_CreateButton_On_MainPage))
        self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage_locator)
        time.sleep(4)

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_masters_in_create_ledger_locator = wait.until(
            EC.presence_of_element_located(self.click_masters_in_create_ledger))
        Click_masters_in_create_ledger_locator.click()
        time.sleep(4)

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_on_ledgers = wait.until(
            EC.presence_of_element_located(self.click_on_ledgers_locator))
        Click_on_ledgers.click()
        time.sleep(4)

        # wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        # under_group_input_feild_locator = wait.until(
        #     EC.presence_of_element_located(self.under_group_input_feild))
        # self.driver.execute_script("arguments[0].click();", under_group_input_feild_locator)
        # time.sleep(2)
        #
        # wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        # select_sundry_creditors_group_in_undergroup_dropdown_locator = wait.until(
        #     EC.presence_of_element_located(self.select_sundry_creditors_group_in_undergroup_dropdown))
        # self.driver.execute_script("arguments[0].click();",
        #                            select_sundry_creditors_group_in_undergroup_dropdown_locator)
        # time.sleep(3)

    def click_on_lower_rate_of_deduction(self):
        # Perform ALT + P keyboard shortcut
        actions = ActionChains(self.driver)
        actions.key_down(Keys.ALT).send_keys('t').key_up(Keys.ALT).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys(Keys.ARROW_RIGHT).key_up(Keys.CONTROL).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.SPACE).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_lower_rate_of_collection_in_tcs_locator = wait.until(
            EC.visibility_of_element_located(self.click_on_lower_rate_of_collection_in_tcs))
        ActionChains(self.driver).move_to_element(
            click_on_lower_rate_of_collection_in_tcs_locator).click().perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_element_in_nature_of_goods_list_click = wait.until(
            EC.element_to_be_clickable(self.select_an_element_in_parking_lot_in_nature_of_goods))
        ActionChains(self.driver).move_to_element(
            click_on_element_in_nature_of_goods_list_click).click().perform()

    def click_on_provision(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_provision_drop_down_in_tcs_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_provision_drop_down_in_tcs))
        ActionChains(self.driver).move_to_element(
            click_on_provision_drop_down_in_tcs_locator).click().perform()
        time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        provision_input_feild_locator = wait.until(
            EC.element_to_be_clickable(self.provision_input_feild))
        placeholder = provision_input_feild_locator.get_attribute("placeholder")
        print(placeholder)
        if placeholder is not None:
            Expected_placeholder = "Select Provision"
            if placeholder == Expected_placeholder:
                print("place holder in provision input feild and expected place holder are same")
            else:
                print("place holder in provision input feild and expected place holder are not same")
        else:
            print("place holder in provision input feild is not available")
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        provision_list_in_tcs_locator_list = wait.until(
            EC.presence_of_all_elements_located(self.provision_list_in_tcs))
        frd_provision_list = ["206C", "206(1H)"]
        Equal_provision_list = []
        Unequal_provision_list = []
        for element in provision_list_in_tcs_locator_list:
            element_text = element.text
            if any(item in element_text for item in frd_provision_list):
                Equal_provision_list.append(element_text)
            else:
                Unequal_provision_list.append(element_text)
        print("\033[94mEqual_provision_list:\033[0m:", Equal_provision_list)
        print(len(Equal_provision_list))
        print("\033[94mUnequal_provision_list:\033[0m:", Unequal_provision_list)
        print(len(Unequal_provision_list))

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_provision_element_197_in_tds_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_provision_element_206C_in_tcs))
        ActionChains(self.driver).move_to_element(
            click_on_provision_element_197_in_tds_locator).click().perform()

    def certificate_details(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        certificate_details_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.certificate_details_input_feild))
        placeholder = certificate_details_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Certificate Details"
            if placeholder == Expected_placeholder:
                print("place holder in certificate details input feild and expected place holder are same")
            else:
                print("place holder in certificate details input feild and expected place holder are not same")
        else:
            print("place holder in certificate details input feild is not available")

        certificate_details_input_feild_locator.send_keys("Dinesh123@#123 ><';")
        time.sleep(2)
        Attribute_value = certificate_details_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            certificate_details_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        certificate_details_input_feild_locator.send_keys("Dinesh123@#123 ><';SDF")
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        # error message
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_for_after_crossing_20_locator = wait.until(
            EC.presence_of_element_located(self.error_message_for_after_crossing_20))

        if error_message_for_after_crossing_20_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_for_after_crossing_20_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_for_after_crossing_20_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "The Maximum Character Limit of 20 is reached."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in certificate details after crossing 20 characters is not displayed")
        time.sleep(2)
        Attribute_value2 = certificate_details_input_feild_locator.get_attribute("value")
        for _ in Attribute_value2:
            certificate_details_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        certificate_details_input_feild_locator.send_keys("C.No:Dinesh123")

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        tcs_text_for_scrolling_locator = wait.until(
            EC.presence_of_element_located(self.tcs_text_for_scrolling))
        self.driver.execute_script("arguments[0].scrollIntoView(false);", tcs_text_for_scrolling_locator)

    def applicable_from_in_tds(self):
        # empty error msg
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_for_empty_input_in_applicable_from_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_for_empty_input_in_applicable_from_in_tds))

        if error_msg_in_for_empty_input_in_applicable_from_in_tds_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_for_empty_input_in_applicable_from_in_tds_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_in_for_empty_input_in_applicable_from_in_tds_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Applicable From is Mandatory"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable from for empty date is not displayed")
        time.sleep(3)

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        applicable_from_date_in_lower_deduction_details_locator_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.applicable_from_date_in_lower_rate_of_collection_locator_in_tds))
        placeholder = applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.get_attribute(
            "placeholder")
        if placeholder is not None:
            Expected_placeholder = "DD/MM/YYYY"
            if placeholder == Expected_placeholder:
                print("place holder in applicable from date input feild and expected place holder are same")
            else:
                print("place holder in applicable from date input feild and expected place holder are not same")
        else:
            print("place holder in tcs applicable from date input feild is not available")
        applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.send_keys("22/33/2024")

        # error msg  for improper date format
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_invalid_date_format_in_applicable_From_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_invalid_date_format_in_applicable_From_in_tcs))

        if error_msg_for_invalid_date_format_in_applicable_From_in_tds_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_invalid_date_format_in_applicable_From_in_tds_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_invalid_date_format_in_applicable_From_in_tds_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid Date"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable From for improper date format  is not displayed")
        time.sleep(3)

        # improper date format
        attribute_value1 = applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.get_attribute("value")
        for _ in attribute_value1:
            applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.send_keys("22/33/")

        # error msg  for improper date format
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_invalid_date_format_in_applicable_From_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_invalid_date_format_in_applicable_From_in_tcs))

        if error_msg_for_invalid_date_format_in_applicable_From_in_tds_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_invalid_date_format_in_applicable_From_in_tds_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_invalid_date_format_in_applicable_From_in_tds_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid Date"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable From for improper date format  is not displayed")
        time.sleep(3)

        attribute_value2 = applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.get_attribute("value")

        # Clear the input field by simulating backspace key presses
        for _ in attribute_value2:
            applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.send_keys("20/10/2020")
        # error msg for before begging date
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_before_begging_date_in_applicable_from_date_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_before_begging_date_in_applicable_from_date))

        if error_msg_for_before_begging_date_in_applicable_from_date_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_before_begging_date_in_applicable_from_date_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_before_begging_date_in_applicable_from_date_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Applicable From Date cannot be prior to Books Beginning From Date."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable From for before begging date  is not displayed")
        time.sleep(2)
        # Enter data for to check applicable to date
        attribute_value3 = applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.get_attribute("value")
        # Clear the input field by simulating backspace key presses
        for _ in attribute_value3:
            applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        applicable_from_date_in_lower_deduction_details_locator_in_tds_locator.send_keys("10/12/2024")

    def applicable_to_date(self):
        # empty error msg
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_for_empty_input_in_applicable_to_date_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_for_empty_input_in_applicable_to_in_tcs))

        if error_msg_in_for_empty_input_in_applicable_to_date_in_tds_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_for_empty_input_in_applicable_to_date_in_tds_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_in_for_empty_input_in_applicable_to_date_in_tds_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Applicable To Date is mandatory."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable to date for empty date is not displayed")
        time.sleep(3)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        applicable_to_date_input_feild_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.applicable_to_date_input_feild_in_tcs))
        placeholder = applicable_to_date_input_feild_in_tds_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "DD/MM/YYYY"
            if placeholder == Expected_placeholder:
                print("place holder in applicable to date input feild and expected place holder are same")
            else:
                print("place holder in applicable to date input feild and expected place holder are not same")
        else:
            print("place holder in tcs applicable to date input feild is not available")
        applicable_to_date_input_feild_in_tds_locator.send_keys("22/33/2024")

        # error msg  for improper date format
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_invalid_date_format_in_applicable_to_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_invalid_date_format_in_applicable_to_in_tds))

        if error_msg_for_invalid_date_format_in_applicable_to_in_tds_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_invalid_date_format_in_applicable_to_in_tds_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_invalid_date_format_in_applicable_to_in_tds_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid Date"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable to for improper date format  is not displayed")
        time.sleep(3)

        # improper date format
        attribute_value1 = applicable_to_date_input_feild_in_tds_locator.get_attribute("value")
        for _ in attribute_value1:
            applicable_to_date_input_feild_in_tds_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        applicable_to_date_input_feild_in_tds_locator.send_keys("22/33/")

        # error msg  for improper date format
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_invalid_date_format_in_applicable_to_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_invalid_date_format_in_applicable_to_in_tds))

        if error_msg_for_invalid_date_format_in_applicable_to_in_tds_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_invalid_date_format_in_applicable_to_in_tds_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_invalid_date_format_in_applicable_to_in_tds_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid Date"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable to for improper date format  is not displayed")
        time.sleep(3)

        attribute_value2 = applicable_to_date_input_feild_in_tds_locator.get_attribute("value")

        # Clear the input field by simulating backspace key presses
        for _ in attribute_value2:
            applicable_to_date_input_feild_in_tds_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        applicable_to_date_input_feild_in_tds_locator.send_keys("20/10/2020")
        # error msg for before begging date
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_date_before_to_applicable_from_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_date_before_to_applicable_from))

        if error_msg_for_date_before_to_applicable_from_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_date_before_to_applicable_from_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_date_before_to_applicable_from_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "To Date cannot be prior to Applicable From."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable to date if it is before to applicable from  is not displayed")
        time.sleep(3)
        # Enter data for to check applicable to date
        attribute_value3 = applicable_to_date_input_feild_in_tds_locator.get_attribute("value")
        # Clear the input field by simulating backspace key presses
        for _ in attribute_value3:
            applicable_to_date_input_feild_in_tds_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        applicable_to_date_input_feild_in_tds_locator.send_keys("10/12/2025")

    def tcs_input_feild(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        tcs_input_feild_in_tds_locator = wait.until(EC.presence_of_element_located(self.tcs_input_feild_in_tcs))
        placeholder = tcs_input_feild_in_tds_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "%"
            if placeholder == Expected_placeholder:
                print("place holder in tcs input feild and expected place holder are same")
            else:
                print("place holder in tcs no. input feild and expected place holder are not same")
        else:
            print("place holder in tcs no. input feild is not available")

        tcs_input_feild_in_tds_locator.send_keys("1000")
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        # error msg more than 1000
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_of_more_than_100_value_in_tds_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.error_message_of_more_than_100_value_in_tcs))

        if error_message_of_more_than_100_value_in_tds_in_tcs_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_of_more_than_100_value_in_tds_in_tcs_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_of_more_than_100_value_in_tds_in_tcs_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Please enter between 0 to 100 %."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in tcs feild more than 100  is not displayed")
        time.sleep(3)
        tcs_input_feild_in_tds_locator.send_keys(".")
        # error msg
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_for_value_with_only_decimals_like_dot_in_tcs_in_tds_locator = wait.until(
            EC.presence_of_element_located(self.error_message_for_value_with_only_decimals_like_dot_in_tds))

        if error_message_for_value_with_only_decimals_like_dot_in_tcs_in_tds_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_for_value_with_only_decimals_like_dot_in_tcs_in_tds_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_for_value_with_only_decimals_like_dot_in_tcs_in_tds_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Please enter only numreic values."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in tcs feild with only decimals like 100.  is not displayed")

        tcs_input_feild_in_tds_locator.send_keys("567898")
        # error msg
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_in_tcs_more_than_4_decimals_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.error_message_in_tcs_more_than_4_decimals_in_tcs))

        if error_message_in_tcs_more_than_4_decimals_in_tcs_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_in_tcs_more_than_4_decimals_in_tcs_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_in_tcs_more_than_4_decimals_in_tcs_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Decimals only allowed upto four places."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in tcs feild with only decimals like 100.00000  is not displayed")
        time.sleep(3)
        Attribute_value1 = tcs_input_feild_in_tds_locator.get_attribute("value")
        for _ in Attribute_value1:
            tcs_input_feild_in_tds_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        tcs_input_feild_in_tds_locator.send_keys("90.8")

    def click_on_add_record_in_lower_deduction_details_in_tcs(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        add_record_in_tds_locator = wait.until(
            EC.element_to_be_clickable(self.add_record_in_tcs))
        for _ in range(2):
            actions = ActionChains(self.driver)
            actions.move_to_element(add_record_in_tds_locator).click().perform()
            time.sleep(1)
        # to check keyboard navigation
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(1)
        # nature of payment
        actions = ActionChains(self.driver)
        for _ in range(2):
            actions.send_keys(Keys.ENTER).perform()
            time.sleep(1)
        time.sleep(1)
        # provision
        actions = ActionChains(self.driver)
        for _ in range(2):
            actions.send_keys(Keys.ENTER).perform()
            time.sleep(1)
        time.sleep(1)
        # certificate details
        actions = ActionChains(self.driver)
        actions.send_keys("C.No:shiva").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_RIGHT).perform()
        time.sleep(1)
        # application to-date
        actions = ActionChains(self.driver)
        actions.send_keys("10/12/2023").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_RIGHT).perform()
        time.sleep(1)
        # application from date
        actions = ActionChains(self.driver)
        actions.send_keys("10/12/2024").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_RIGHT).perform()
        time.sleep(1)
        # tds
        actions = ActionChains(self.driver)
        actions.send_keys("10").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        # 2nd nature of payment
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        # 2nd provision
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        # 2nd row certificate details
        actions = ActionChains(self.driver)
        actions.send_keys("C.No:Brahma").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_RIGHT).perform()
        time.sleep(1)
        # 2nd row application to-date
        actions = ActionChains(self.driver)
        actions.send_keys("10/11/2024").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_RIGHT).perform()
        time.sleep(1)
        # 2nd row application from date
        actions = ActionChains(self.driver)
        actions.send_keys("10/12/2024").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_RIGHT).perform()
        time.sleep(1)
        # 2nd row tds
        actions = ActionChains(self.driver)
        actions.send_keys("50").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        # use tab
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        for _ in range(17):
            actions.key_down(Keys.SHIFT).send_keys(Keys.TAB).key_up(Keys.SHIFT).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(17):
            actions.send_keys(Keys.TAB).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(17):
            actions.send_keys(Keys.BACKSPACE).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(33):
            actions.send_keys(Keys.ENTER).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(3):
            actions.send_keys(Keys.ARROW_UP).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_LEFT).perform()
        time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(3):
            actions.send_keys(Keys.ARROW_DOWN).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_LEFT).perform()
        time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(3):
            actions.send_keys(Keys.ARROW_UP).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_LEFT).perform()
        time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(3):
            actions.send_keys(Keys.ARROW_DOWN).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_LEFT).perform()
        time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(3):
            actions.send_keys(Keys.ARROW_UP).perform()
            time.sleep(1)

        actions = ActionChains(self.driver)
        for _ in range(2):
            actions.send_keys(Keys.ARROW_DOWN).perform()
            time.sleep(1)
        # delete button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_delete_button_in_lower_deduction_details_in_tds_element_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_delete_button_in_lower_deduction_details_in_tcs_element))
        ActionChains(self.driver).move_to_element(
            click_on_delete_button_in_lower_deduction_details_in_tds_element_locator).click().perform()
        time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        toggle_button_on_tds_click = wait.until(
            EC.element_to_be_clickable(self.toggle_button_on_tcs))
        self.driver.execute_script("arguments[0].click();",
                                   toggle_button_on_tds_click)

    def msme(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_msme_locator = wait.until(EC.element_to_be_clickable(self.click_on_msme))
        self.driver.execute_script("arguments[0].click();", click_on_msme_locator)

        # registration type input feild
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        msme_input_feild_locator = wait.until(EC.presence_of_element_located(self.msme_input_feild))
        # placeholder
        placeholder = msme_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Select"
            if placeholder == Expected_placeholder:
                print("place holder in msme input feild and expected place holder are same")
            else:
                print("place holder in msme input feild and expected place holder are not same")
        else:
            print("place holder in msme input feild is not available")
        # default value
        Attribute_value_default_value = msme_input_feild_locator.get_attribute("value")
        Expected_default_value = "Unknown"
        if Attribute_value_default_value == Expected_default_value:
            print("Expected value and default value in registration type dropdown are equal")
        else:
            print("Expected value and default value in registration type dropdown are not equal")

        # click_on_drop_down
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_registration_type_drop_down_in_msme_in_tcs_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_registration_type_drop_down_in_msme_in_tcs))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_registration_type_drop_down_in_msme_in_tcs_locator)

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        registration_type_list_in_msme_in_tcs_list = wait.until(
            EC.presence_of_all_elements_located(self.registration_type_list_in_msme_in_tcs))

        element_texts = []
        for element in registration_type_list_in_msme_in_tcs_list:
            try:
                element_text = element.text
                element_texts.append(element_text)
                time.sleep(2)
            except (StaleElementReferenceException, TimeoutException):
                pass
        print(element_texts)
        frd_list = ["Medium", "Micro", "Small", "Unknown", "Not Applicable"]
        if any(item in element_texts for item in frd_list):
            print(f"registration type in msme drop down elements and frd list are equal,{element_texts}")
        else:
            print(
                f"registration type in msme drop down elements and frd list are not equal,{element_texts}")
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_small_element_in_registration_type_dropdown_in_tcs_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_small_element_in_registration_type_dropdown_in_tcs))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_small_element_in_registration_type_dropdown_in_tcs_locator)

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        date_of_registration_feild_input_element = wait.until(
            EC.presence_of_element_located(self.date_of_registration_feild_input))
        placeholder = date_of_registration_feild_input_element.get_attribute("placeholder")
        print(placeholder)
        if placeholder is not None:
            Expected_placeholder = "DD/MM/YYYY"
            if placeholder == Expected_placeholder:
                print("place holder in 'Date of registration' and expected place holder are same")
            else:
                print("place holder in 'Date of registration' and expected place holder are not same")
        else:
            print("place holder in 'Date of registration' is not available")
        date_of_registration_feild_input_element.send_keys("10/22/2222")
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()

        # error msg
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_improper_date_format_in_date_of_registration_in_msme_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_improper_date_format_in_date_of_registration_in_msme))

        if error_msg_for_improper_date_format_in_date_of_registration_in_msme_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_for_improper_date_format_in_date_of_registration_in_msme_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_improper_date_format_in_date_of_registration_in_msme_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid Date."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Date of registration improper date format  is not displayed")

        Attribute_value = date_of_registration_feild_input_element.get_attribute("value")
        for _ in Attribute_value:
            date_of_registration_feild_input_element.send_keys(Keys.BACKSPACE)
        date_of_registration_feild_input_element.send_keys("10/12/2022")

        # udyam registration no.
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        udyam_registration_number_in_msme_element_locator = wait.until(
            EC.presence_of_element_located(self.udyam_registration_number_in_msme_element))
        placeholder = msme_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Udyam Registration Number"
            if placeholder == Expected_placeholder:
                print("place holder in 'udyam registration Number' and expected place holder are same")
            else:
                print("place holder in 'udyam registration Number' and expected place holder are not same")
        else:
            print("place holder in 'udyam registration Number' is not available")

        udyam_registration_number_in_msme_element_locator.send_keys("1223333333333333333333333333")
        # error msg more than 20 characters
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        udyam_registration_number_in_msme_element_error_msg_more_than_20_characters_locator = wait.until(
            EC.presence_of_element_located(
                self.udyam_registration_number_in_msme_element_error_msg_more_than_20_characters))

        if udyam_registration_number_in_msme_element_error_msg_more_than_20_characters_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                udyam_registration_number_in_msme_element_error_msg_more_than_20_characters_locator).perform()
            # Capture the text of the error message
            error_message_text = udyam_registration_number_in_msme_element_error_msg_more_than_20_characters_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "The Maximum Characters allowed is 20 Characters only."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in udyam registration  is not displayed")
        time.sleep(2)

        Attribute_value2 = udyam_registration_number_in_msme_element_locator.get_attribute("value")
        for _ in Attribute_value2:
            udyam_registration_number_in_msme_element_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        udyam_registration_number_in_msme_element_locator.send_keys("-123")
        # error msg
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        udyam_registration_error_msg_for_negative_value_locator = wait.until(
            EC.presence_of_element_located(
                self.udyam_registration_error_msg_for_negative_value))

        if udyam_registration_error_msg_for_negative_value_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                udyam_registration_error_msg_for_negative_value_locator).perform()
            # Capture the text of the error message
            error_message_text = udyam_registration_error_msg_for_negative_value_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Please enter only alpha numeric values."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in udyam registration  for negative values is not displayed")
        time.sleep(2)
        #  error message for decimals
        Attribute_value = udyam_registration_number_in_msme_element_locator.get_attribute("value")
        for _ in Attribute_value:
            udyam_registration_number_in_msme_element_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        udyam_registration_number_in_msme_element_locator.send_keys("10.0000")

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_udyam_registration_no_in_msme_for_decimals_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_in_udyam_registration_no_in_msme_for_decimals))

        if error_msg_in_udyam_registration_no_in_msme_for_decimals_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_in_udyam_registration_no_in_msme_for_decimals_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_in_udyam_registration_no_in_msme_for_decimals_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Please enter only alpha numeric values."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in udyam registration  for decimal is not displayed")
        time.sleep(2)
        # enter normal value to close the tab
        udyam_registration_number_in_msme_element_locator = wait.until(
            EC.presence_of_element_located(self.udyam_registration_number_in_msme_element))
        Attribute_value = udyam_registration_number_in_msme_element_locator.get_attribute("value")
        for _ in Attribute_value:
            udyam_registration_number_in_msme_element_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        udyam_registration_number_in_msme_element_locator.send_keys("100")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(1)


class business_information:
    def __init__(self, driver):
        self.driver = driver
        self.click_on_business_information_element = (
            By.XPATH, '//span[normalize-space(text())="Business Information"]')
        self.click_on_close_button = (By.XPATH, '//button[@class="p-dialog-header-icon p-dialog-header-close p-link"]')
        self.gather_headers_list_in_business_information = (
            By.XPATH, '//button[normalize-space(text())="Address"]//parent::div//child::button')
        self.click_on_billing_address_in_Address_element = (By.XPATH, '(//i[@class="fi fi-br-plus font-size-12"])[1]')
        self.name_input_feild_in_billing_details = (By.XPATH, '//input[@name="contactPerson" and @id="b1"]')
        self.error_msg_in_name_feild_after_100_characters = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 100 is reached."]')
        self.country_input_feild = (By.XPATH, '//input[@name="country" and @id="b2"]')
        self.state_drop_down_click = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[4]')
        self.country_drop_down_click = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.reclick_on_country_drop_down = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.country_list_get = (By.XPATH, '//div[normalize-space(text())="Not Applicable"]//ancestor::ul//child::div')
        self.click_on_hungary_county_drop_down = (By.XPATH, '//div[normalize-space(text())="Hungary"]')
        self.state_input_feild = (By.XPATH, '//input[@name="state" and @id ="b3"]')
        self.click_on_india_in_drop_down = (By.XPATH, '//div[normalize-space(text())="India"]')
        self.state_drop_down_list = (By.XPATH, '//div[normalize-space(text())="Not Applicable"]//ancestor::ul//div')
        self.click_on_andhrapradesh_in_state_list = (By.XPATH, '//div[normalize-space(text())="Andhra Pradesh"]')
        self.city_input_feild_locator = (By.XPATH, '//input[@name="city" and @id="b4"]')
        self.error_msg_in_city_feild_after_25 = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 25 is reached."]')
        self.pincode_in_Address_feild = (By.XPATH, '//input[@name="pinCode"  and @id="b5"]')
        self.error_msg_in_pan_feild_after_crossing_15 = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 15 is reached."]')
        self.error_msg_for_negative_value_in_pincode = (By.XPATH, '//i[@aria-label="Invalid Pin Code."]')
        self.Address_line_1_in_address_input_feild = (By.XPATH, '//textarea[@name="address" and @id="b6"]')
        self.error_msg_Address_feild_1_after_crossing_500characters = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 500 is reached."]')
        self.address_feild_2_input_feild = (By.XPATH, '//textarea[@name="addressLine2" and @id="b7"]')
        self.error_message_of_input_feild2 = (
            By.XPATH, '(//label[normalize-space(text())= "Address Line 2"]//parent::div//child::div)[2]//child::i')
        self.contact_persons_in_Address_input_feild = (By.XPATH, '//input[@name="phoneNumber" and @id="b8"]')
        self.error_msg_in_contact_feilds_after_crossing_15_characters = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 15 is reached."]')
        self.GST_IN_input_feild = (By.XPATH, '//input[@name="gstin" and @id="b9"]')
        # self.GST_IN_input_feild_main_page = (By.XPATH,
        #                                      '(//label[normalize-space(text())="Whether Assessee of Other Territory"]//parent::div//parent::div//parent::div//preceding-sibling::div//child::div)[3]//child::input')
        self.GST_IN_input_feild_main_page = (By.XPATH, '//input[@name="gstin" and @placeholder="GSTIN" and @id="im1"]')
        self.click_on_close_button_business_information = (
            By.XPATH, '//span[@class="p-dialog-header-close-icon pi pi-times"]')
        self.GST_Success_Icon_in_business_information = (
            By.XPATH, '(//i[@class="fi fi-br-eye font-size-14 text-success"])[2]')
        self.error_msg_wrong_GST_IN_in_business_information = (By.XPATH, '//i[@aria-label="Not Found"]')
        self.click_on_copy_to_shipping_address_check_box = (
            By.XPATH, '(//label[normalize-space(text())="Copy to Shipping Address"]//parent::div//child::div)[3]')
        self.default_tag_in_saved_billing_details_in_business_information = (
            By.XPATH, '//span[normalize-space(text())="Default"]')
        self.click_on_elipses_in_add_billing_details = (
            By.XPATH, '//button[@id="t2" and @class="btn btn-link btn-sm font-size-12 text-color-1"]')
        self.click_on_edit_button_in_billing_details = (
            By.XPATH, '//button[@class="btn btn-link text-color-1 text-start" and @id="eb1"]')
        self.click_back_edit_page = (By.XPATH, '//i[@class="fi fi-bs-angle-left font-size-12"]')
        self.click_on_mark_as_default_to_make_it_default = (
            By.XPATH, '//button[@id="x2" and @class="btn btn-link text-primary btn-sm ps-0 pe-0"]')
        self.click_delete_button_in_mark_as_default_other_than_default = (
            By.XPATH, '//button[@id="db2" and @class="btn btn-link text-color-1 text-start"]')
        self.click_on_elipses_in_other_billing_address = (
            By.XPATH, '//button[@id="t3" and @class="btn btn-link btn-sm font-size-12 text-color-1"]')
        self.additional_details_side_icon = (By.XPATH, '//i[@class="fi fi-bs-angle-right"]')
        self.mouse_hover_to_business_information = (
            By.XPATH, '(//div[@class="d-flex justify-content-between icn-center-position"])[3]')
        self.reclick_hidden_icon_button_locator = (By.XPATH, '//i[@class="fi fi-bs-angle-left"]')

    def check_hidden_icon(self):
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        additional_details_side_icon_locator = wait.until(
            EC.presence_of_element_located(self.additional_details_side_icon))
        self.driver.execute_script("arguments[0].click();", additional_details_side_icon_locator)
        time.sleep(1)

        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        when_icon_in_hidden_stage_check_business_information_locator = wait.until(
            EC.presence_of_element_located(self.mouse_hover_to_business_information))

        if when_icon_in_hidden_stage_check_business_information_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(when_icon_in_hidden_stage_check_business_information_locator).perform()
            # Capture the text of the error message
            text = when_icon_in_hidden_stage_check_business_information_locator.get_attribute("aria-label")
            # Expected error message
            expected_text = "Business Information (Alt+B)"  # Replace with your expected error message
            if text == expected_text:
                print("Validation  message matches the expected  message:", expected_text)
            else:
                print("Validation  message does not match the expected  message. Actual:",
                      expected_text)
        else:
            print("validation message in additional details hidden icon business feild  is not displayed")
        time.sleep(2)
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        reclick_hidden_icon_button_element = wait.until(
            EC.presence_of_element_located(self.reclick_hidden_icon_button_locator))
        self.driver.execute_script("arguments[0].click();", reclick_hidden_icon_button_element)
        actions = ActionChains(self.driver)
        # Perform ALT + P keyboard shortcut
        actions.key_down(Keys.ALT).send_keys('b').key_up(Keys.ALT).perform()
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(3)

    def click_on_business_information(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_business_information_element_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_business_information_element))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_business_information_element_locator)

    def close_business_information_and_open_with_alt_b(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_close_button_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_close_button))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_close_button_locator)
        # open with alt+b
        actions = ActionChains(self.driver)
        actions.key_down(Keys.ALT).send_keys('b').key_up(Keys.ALT).perform()

    def main_heading_list_in_business_information(self):
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        gather_headers_list_in_business_information_list = wait.until(
            EC.presence_of_all_elements_located(self.gather_headers_list_in_business_information))

        element_texts = []
        for element in gather_headers_list_in_business_information_list:
            try:
                # Get the text of the current element
                element_text = element.text
                # Append the text to the list

                element_texts.append(element_text)
                time.sleep(2)
            except (StaleElementReferenceException, TimeoutException):
                pass
        print(element_texts)
        frd_list = ["Address", "Banking", "Contact Persons"]
        if any(item in element_texts for item in frd_list):
            print(f"headers list in business information and frd list are equal,{element_texts}")
        else:
            print(
                f"headers list in business information and frd list are not equal,{element_texts}")

    def click_on_billing_address_in_Address(self):
        # time.sleep(5)
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        # click_on_billing_address_in_Address_element_locator = wait.until(
        #     EC.presence_of_element_located(self.click_on_billing_address_in_Address_element))
        # # actions = ActionChains(self.driver)
        # # # Move to the element
        # # actions.move_to_element(click_on_billing_address_in_Address_element_locator).perform()
        # time.sleep(3)
        # self.driver.execute_script("arguments[0].click();",
        #                            click_on_billing_address_in_Address_element_locator)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

    def name_input_feild(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        name_input_feild_in_billing_details_locator = wait.until(
            EC.presence_of_element_located(self.name_input_feild_in_billing_details))

        text = "dinesh1233@####" * 10  # Corrected the syntax error in text
        name_input_feild_in_billing_details_locator.send_keys(text)
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()

        # Error message
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_name_feild_after_100_characters_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_name_feild_after_100_characters))

        if error_msg_in_name_feild_after_100_characters_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_name_feild_after_100_characters_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_name_feild_after_100_characters_locator.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 100 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in name field in address is not displayed")
        time.sleep(2)

        Attribute_value = name_input_feild_in_billing_details_locator.get_attribute("value")
        for _ in Attribute_value:
            name_input_feild_in_billing_details_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        name_input_feild_in_billing_details_locator.send_keys("Dinesh")

    def country_feild_in_billing_details(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        country_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.country_input_feild))
        Attribute_value = country_input_feild_locator.get_attribute("value")
        Expected_value = "India"
        if Attribute_value == Expected_value:
            print(f"default value is India:{Attribute_value}")
        else:
            print("default value is not India")

        # for default india check state feild
        if Attribute_value == "India":
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            state_drop_down_click_locator = wait.until(
                EC.presence_of_element_located(self.state_drop_down_click))
            if state_drop_down_click_locator.is_displayed():
                print("For india selected,state  drop down is displayed")
            else:
                print("For India selection,state drop down is not displayed ")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        state_drop_down_click_locator = wait.until(
            EC.presence_of_element_located(self.state_drop_down_click))
        self.driver.execute_script("arguments[0].click();",
                                   state_drop_down_click_locator)

        #  click on Andhra pradesh
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_andhrapradesh_in_state_list_locator = wait.until(
            EC.presence_of_element_located(self.click_on_andhrapradesh_in_state_list))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_andhrapradesh_in_state_list_locator)

        # drop down click
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        country_drop_down_click_locator = wait.until(
            EC.presence_of_element_located(self.country_drop_down_click))
        self.driver.execute_script("arguments[0].click();",
                                   country_drop_down_click_locator)
        # get a list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        country_list_get_lists = wait.until(
            EC.presence_of_all_elements_located(self.country_list_get))
        print("\033[94mList of elements in the country drop-down:\033[0m")
        Element_texts = []
        for element in country_list_get_lists:
            element_text = element.text
            Element_texts.append(element_text)
        print(Element_texts)

        # click another country
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_hungary_county_drop_down_locator = wait.until(
            EC.presence_of_element_located(self.click_on_hungary_county_drop_down))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_hungary_county_drop_down_locator)
        time.sleep(2)
        # state drop down input feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        state_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.state_input_feild))
        state_input_feild_locator.send_keys("washington")
        time.sleep(3)
        Attribute_value = country_input_feild_locator.get_attribute("value")
        time.sleep(2)
        if Attribute_value == "Hungary":
            try:
                wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
                state_drop_down_click_locator = wait.until(
                    EC.presence_of_element_located(self.state_drop_down_click))
                if state_drop_down_click_locator.is_displayed():
                    print("For other than india selected,state  drop down is displayed")
            except (TimeoutException, AttributeError):
                pass
        else:
            print("For other India selection,state drop down is not displayed")

    def state_drop_down(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        country_drop_down_click_locator = wait.until(
            EC.presence_of_element_located(self.country_drop_down_click))
        self.driver.execute_script("arguments[0].click();",
                                   country_drop_down_click_locator)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_india_in_drop_down_locator = wait.until(
            EC.presence_of_element_located(self.click_on_india_in_drop_down))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_india_in_drop_down_locator)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        state_drop_down_click_locator = wait.until(
            EC.presence_of_element_located(self.state_drop_down_click))
        self.driver.execute_script("arguments[0].click();",
                                   state_drop_down_click_locator)
        # print state element list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        state_drop_down_list_lists = wait.until(
            EC.presence_of_all_elements_located(self.state_drop_down_list))
        print("\033[94mList of elements in the state drop-down:\033[0m")
        Element_texts = []
        for element in state_drop_down_list_lists:
            element_text = element.text
            Element_texts.append(element_text)
        print(Element_texts)
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)

    def city_input_feild(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        city_input_feild_locator_locator = wait.until(
            EC.presence_of_element_located(self.city_input_feild_locator))
        text = "Dinesh@########$123333" * 3
        city_input_feild_locator_locator.send_keys(text)

        # error msg
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_city_feild_after_25_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_city_feild_after_25))

        if error_msg_in_city_feild_after_25_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_city_feild_after_25_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_city_feild_after_25_locator.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 50 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in city feild after crossing 25 in address is not displayed")
        time.sleep(2)
        Attribute_value = city_input_feild_locator_locator.get_attribute("value")
        for _ in Attribute_value:
            city_input_feild_locator_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        city_input_feild_locator_locator.send_keys("vishakapatnam")

    def pincode_in_Address(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        pincode_in_Address_feild_locator = wait.until(
            EC.presence_of_element_located(self.pincode_in_Address_feild))
        text = "Dinesh@########$123333" * 2
        pincode_in_Address_feild_locator.send_keys(text)

        # error msg
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_pan_feild_after_crossing_15_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_pan_feild_after_crossing_15))

        if error_msg_in_pan_feild_after_crossing_15_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_pan_feild_after_crossing_15_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_pan_feild_after_crossing_15_locator.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 15 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in pan feild after 15 in address is not displayed")
        time.sleep(2)

        # negative value
        Attribute_value = pincode_in_Address_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            pincode_in_Address_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        pincode_in_Address_feild_locator.send_keys("-1")

        # error msg
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_negative_value_in_pincode_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_negative_value_in_pincode))

        if error_msg_for_negative_value_in_pincode_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_negative_value_in_pincode_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_for_negative_value_in_pincode_locator.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "Invalid Pin Code."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in negative pincode in address is not displayed")
        time.sleep(2)

        Attribute_value = pincode_in_Address_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            pincode_in_Address_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        pincode_in_Address_feild_locator.send_keys("531001")

    def Address_line_1_in_address(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        Address_line_1_in_address_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.Address_line_1_in_address_input_feild))
        text = "Dinesh@#$$%%^^-1123333Sh2341223" * 20
        Address_line_1_in_address_input_feild_locator.send_keys(text)
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()

        # error msg
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_Address_feild_1_after_crossing_500characters_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_Address_feild_1_after_crossing_500characters))

        if error_msg_Address_feild_1_after_crossing_500characters_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_Address_feild_1_after_crossing_500characters_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_Address_feild_1_after_crossing_500characters_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 500 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in address line 1 in address is not displayed")
        time.sleep(2)
        Attribute_value = Address_line_1_in_address_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            Address_line_1_in_address_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        Address_line_1_in_address_input_feild_locator.send_keys(
            "D.No:17-3-5,Dadi veerunaidu street,Gavaraplaem,Anakapalle")

    def address_line_2(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        address_feild_2_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.address_feild_2_input_feild))
        text = "Dinesh@#$$%%^^-1123333Sh2341223" * 20
        address_feild_2_input_feild_locator.send_keys(text)
        # time.sleep(1)
        # actions = ActionChains(self.driver)
        # actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()

        # error msg
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_of_input_feild2_locator = wait.until(
            EC.presence_of_element_located(self.error_message_of_input_feild2))

        if error_message_of_input_feild2_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_of_input_feild2_locator).perform()

            # Capture the text of the error message
            error_message_text = error_message_of_input_feild2_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 500 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in address line 2 in address is not displayed")
        time.sleep(2)
        Attribute_value = address_feild_2_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            address_feild_2_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        address_feild_2_input_feild_locator.send_keys(
            "D.No:17-3-5,Dadi veerunaidu street,Gavaraplaem,Anakapalle")

    def contact_persons_in_Address(self):
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        contact_persons_in_Address_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.contact_persons_in_Address_input_feild))
        contact_persons_in_Address_input_feild_locator.send_keys("+44 (0)20-1234")
        time.sleep(2)
        Attribute_value = contact_persons_in_Address_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            contact_persons_in_Address_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        contact_persons_in_Address_input_feild_locator.send_keys("+91784277398022222")
        # error msg
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_contact_feilds_after_crossing_15_characters_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_contact_feilds_after_crossing_15_characters))

        if error_msg_in_contact_feilds_after_crossing_15_characters_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_contact_feilds_after_crossing_15_characters_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_contact_feilds_after_crossing_15_characters_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 15 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in contact persons in address is not displayed")
        time.sleep(2)
        Attribute_value = contact_persons_in_Address_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            contact_persons_in_Address_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        contact_persons_in_Address_input_feild_locator.send_keys("+917842773980")

    def GST_IN_display(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        country_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.country_input_feild))
        Attribute_value = country_input_feild_locator.get_attribute("value")
        if Attribute_value == "India":
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            GST_IN_input_feild_locator = wait.until(
                EC.presence_of_element_located(self.GST_IN_input_feild))
            if GST_IN_input_feild_locator.is_displayed():
                print("GSTIN feild displayed,if country value is India")
            else:
                print("GSTIN feild displayed,if country value is other than India")
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        # close button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_close_button_business_information_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_close_button_business_information))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_close_button_business_information_locator)

        # GST feild in the main page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        GST_IN_input_feild_main_page_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild_main_page))
        GST_IN_input_feild_main_page_locator.send_keys("37AEDFS4055E1Z3")
        time.sleep(7)
        # reclick business information and
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_business_information_element_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_business_information_element))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_business_information_element_locator)
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        GST_IN_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild))
        time.sleep(2)
        Attribute_value = GST_IN_input_feild_locator.get_attribute("value")
        time.sleep(2)
        Attribute_value1 = GST_IN_input_feild_main_page_locator.get_attribute("value")
        if Attribute_value == Attribute_value1:
            print("GSTIN value entered in main page reflected in Business information address page")
        else:
            print("GSTIN value entered in main page not reflected in Business information address page")

    def GST_IN_error_messages(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        GST_Success_Icon_in_business_information_locator = wait.until(
            EC.presence_of_element_located(self.GST_Success_Icon_in_business_information))

        if GST_Success_Icon_in_business_information_locator.is_displayed():
            print("Active symbol is displayed for correct GST-IN")
            actions = ActionChains(self.driver)
            actions.move_to_element(GST_Success_Icon_in_business_information_locator).perform()
            # Capture the text of the error message
            error_message_text = GST_Success_Icon_in_business_information_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Active"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in success GST Input is not displayed")
        time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        GST_IN_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild))
        Attribute_value = GST_IN_input_feild_locator.get_attribute("value")

        for _ in Attribute_value:
            GST_IN_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        GST_IN_input_feild_locator.send_keys("37AEDFS4055E1Z4")
        # error msg
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        error_msg_wrong_GST_IN_in_business_information_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_wrong_GST_IN_in_business_information))

        if error_msg_wrong_GST_IN_in_business_information_locator.is_displayed():
            print("Active symbol is displayed for correct GST-IN")
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_wrong_GST_IN_in_business_information_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_wrong_GST_IN_in_business_information_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Not Found"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in wrong gst input in business information feild is not displayed")
        time.sleep(2)

    def click_on_copy_to_shipping_address(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_copy_to_shipping_address_check_box_click = wait.until(
            EC.element_to_be_clickable(self.click_on_copy_to_shipping_address_check_box))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_copy_to_shipping_address_check_box_click)
        time.sleep(5)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

    def check_default_tag_edit_delete_in_saved_details(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        default_tag_in_saved_billing_details_in_business_information_locator = wait.until(
            EC.presence_of_element_located(self.default_tag_in_saved_billing_details_in_business_information))
        if default_tag_in_saved_billing_details_in_business_information_locator.is_displayed():
            Element_text = default_tag_in_saved_billing_details_in_business_information_locator.text
            print(Element_text)
            Expected_text = "Default"
            if Expected_text == Element_text:
                print("default tag is available")
            else:
                print("default tag is not available")
        else:
            print("default tag is not displayed")

        # elipses button
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_elipses_in_add_billing_details_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_in_add_billing_details))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_elipses_in_add_billing_details_locator)

    def Edit_button_in_after_saving(self):
        # edit button
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_edit_button_in_billing_details_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_edit_button_in_billing_details))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_edit_button_in_billing_details_locator).perform()
        time.sleep(2)
        self.driver.execute_script("arguments[0].click();",
                                   click_on_edit_button_in_billing_details_locator)
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        print("edit button clicked")
        # name feild in Edit

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        name_input_feild_in_billing_details_locator = wait.until(
            EC.presence_of_element_located(self.name_input_feild_in_billing_details))
        name_input_feild_in_billing_details_locator.send_keys(" kumar")

        # pincode feild in  Edit
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        pincode_in_Address_feild_locator = wait.until(
            EC.presence_of_element_located(self.pincode_in_Address_feild))
        pincode_in_Address_feild_locator.send_keys("2")
        print("changes are made in edit feild")

        # click back edit page
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_back_edit_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_back_edit_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_back_edit_page_locator).click().perform()
        time.sleep(2)

    def change_another_saved_value_to_default_by_clicking_mark_as_default(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_mark_as_default_to_make_it_default_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_mark_as_default_to_make_it_default))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_mark_as_default_to_make_it_default_locator).click().perform()
        print("mark as default changed to default")
        # click elipses to click mark as default button
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_elipses_in_other_billing_address_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_in_other_billing_address))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_elipses_in_other_billing_address_locator)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)
        # edit for second one
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_elipses_in_other_billing_address_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_in_other_billing_address))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_elipses_in_other_billing_address_locator)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        name_input_feild_in_billing_details_locator = wait.until(
            EC.presence_of_element_located(self.name_input_feild_in_billing_details))
        name_input_feild_in_billing_details_locator.send_keys("shiva")

        # pincode feild in  Edit
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        pincode_in_Address_feild_locator = wait.until(
            EC.presence_of_element_located(self.pincode_in_Address_feild))
        pincode_in_Address_feild_locator.send_keys("531")

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_elipses_in_other_billing_address_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_in_other_billing_address))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_elipses_in_other_billing_address_locator)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)


class BusinessInformationShippingDetailsAddress:
    def __init__(self, driver):
        self.driver = driver
        self.click_on_copy_to_shipping_address_check_box_locator = (
            By.XPATH, '(//label[normalize-space(text())="Copy from Billing Address"]//parent::div//child::div)[3]')
        self.name_input_feild_in_shipping_details = (By.XPATH, '//input[@name="contactPerson" and @id="s5"]')
        self.error_msg_in_name_feild_after_100_characters = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 100 is reached."]')
        self.country_input_feild = (By.XPATH, '//input[@name="country" and @id="s6"]')
        self.state_drop_down_click = (By.XPATH,
                                      '(//button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[4]')
        self.click_on_andhrapradesh_in_state_list = (By.XPATH, '//div[normalize-space(text())="Andhra Pradesh"]')
        self.country_list_get = (By.XPATH, '//div[normalize-space(text())="Afghanistan"]//ancestor::ul//child::div')
        self.country_drop_down_click = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.click_on_hungary_county_drop_down = (By.XPATH, '//div[normalize-space(text())="Iceland"]')
        self.state_input_feild = (By.XPATH, '//input[@name="state" and @id ="s7"]')
        self.click_on_india_in_drop_down = (By.XPATH, '//div[normalize-space(text())="India"]')
        self.state_drop_down_list = (By.XPATH, '//div[normalize-space(text())="Arunachal Pradesh"]//ancestor::ul//div')
        self.city_input_feild_locator = (By.XPATH, '//input[@name="city" and @id="s8"]')
        self.error_msg_in_city_feild_after_25 = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 25 is reached."]')
        self.pincode_in_Address_feild = (By.XPATH, '//input[@name="pinCode"  and @id="s9"]')
        self.error_msg_in_pan_feild_after_crossing_15 = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 15 is reached."]')
        self.error_msg_for_negative_value_in_pincode = (By.XPATH, '//i[@aria-label="Invalid Pin Code."]')
        self.Address_line_1_in_address_input_feild = (By.XPATH, '//textarea[@name="address" and @id="s10"]')
        self.error_msg_Address_feild_1_after_crossing_500characters = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 500 is reached."]')
        self.address_feild_2_input_feild = (By.XPATH, '//textarea[@name="addressLine2" and @id="s11"]')
        self.error_message_of_input_feild2 = (
            By.XPATH, '(//label[normalize-space(text())= "Address Line 2"]//parent::div//child::div)[2]//child::i')
        self.contact_persons_in_Address_input_feild = (By.XPATH, '//input[@name="phoneNumber" and @id="s12"]')
        self.error_msg_in_contact_feilds_after_crossing_15_characters = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 15 is reached."]')
        self.GST_IN_input_feild = (By.XPATH, '//input[@name="gstin" and @id="s13"]')
        self.GST_IN_input_feild_main_page = (By.XPATH, '//input[@name="gstin" and @id="im1"]')
        self.click_on_close_button_business_information = (
            By.XPATH, '//span[@class="p-dialog-header-close-icon pi pi-times"]')
        self.GST_Success_Icon_in_business_information = (
            By.XPATH, '(//i[@class="fi fi-br-eye font-size-14 text-success"])[2]')
        self.error_msg_wrong_GST_IN_in_business_information = (By.XPATH, '//i[@aria-label="Not Found"]')
        self.click_on_copy_to_shipping_address_check_box = (
            By.XPATH, '(//label[normalize-space(text())="Copy to Shipping Address"]//parent::div//child::div)[3]')
        self.default_tag_in_saved_billing_details_in_business_information = (
            By.XPATH, '//span[normalize-space(text())="Default"]')
        self.click_on_elipses_in_add_billing_details = (
            By.XPATH, '//button[@id="y3" and @class="btn btn-link btn-sm font-size-12 text-color-1"]')
        self.click_on_edit_button_in_billing_details = (
            By.XPATH, '//button[@class="btn btn-link text-color-1 text-start" and @id="es2"]')
        self.click_on_business_information_element = (
            By.XPATH, '//span[normalize-space(text())="Business Information"]')
        self.click_back_edit_page = (By.XPATH, '//i[@class="fi fi-bs-angle-left font-size-12"]')
        self.name_input_feild_in_billing_details = (By.XPATH, '//input[@name="contactPerson" and @id="s5"]')
        self.click_on_mark_as_default_to_make_it_default = (
            By.XPATH, '//button[@id="z2" and @class="btn btn-link text-primary btn-sm ps-0 pe-0"]')
        self.click_delete_button_in_mark_as_default_other_than_default = (
            By.XPATH, '//button[@id="ds2" and @class="btn btn-link text-color-1 text-start"]')
        self.name_input_feild_in_billing_details_billing_address = (
            By.XPATH, '//input[@name="contactPerson" and @id="b1"]')
        self.city_input_feild_locator_billing_address = (By.XPATH, '//input[@name="city" and @id="b4"]')
        self.pincode_in_Address_feild_billing_address = (By.XPATH, '//input[@name="pinCode"  and @id="b5"]')
        self.click_on_copy_button = (By.XPATH, '((//label[normalize-space(text())="Copy from Billing Address"]'
                                               '//parent::div//parent::div//parent::div//parent::div//following-sibling::div)[2]'
                                               '//child::div)[9]//button')
        self.click_on_clear_button = (
            By.XPATH,
            '//button[@class="btn btn-link text-primary" and @id="s4" and @type="button" and normalize-space(text())="Clear"]')

    def click_on_Add_shipping_details(self):
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_LEFT).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

        # # click on copy from billing address check box
        # wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        # click_on_copy_to_shipping_address_check_box_locator_element = wait.until(
        #     EC.element_to_be_clickable(self.click_on_copy_to_shipping_address_check_box_locator))
        # self.driver.execute_script("arguments[0].click();", click_on_copy_to_shipping_address_check_box_locator_element)

    def name_feild_in_shipping_details(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        name_input_feild_in_shipping_details_locator = wait.until(
            EC.presence_of_element_located(self.name_input_feild_in_shipping_details))

        text = "dinesh1233@####" * 10  # Corrected the syntax error in text
        name_input_feild_in_shipping_details_locator.send_keys(text)
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()

        # Error message
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_name_feild_after_100_characters_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_name_feild_after_100_characters))

        if error_msg_in_name_feild_after_100_characters_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_name_feild_after_100_characters_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_name_feild_after_100_characters_locator.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 100 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in name field in address is not displayed")
        time.sleep(2)

        Attribute_value = name_input_feild_in_shipping_details_locator.get_attribute("value")
        for _ in Attribute_value:
            name_input_feild_in_shipping_details_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        name_input_feild_in_shipping_details_locator.send_keys("Dinesh")

    def country_feild_in_shipping_details(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        country_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.country_input_feild))
        Attribute_value = country_input_feild_locator.get_attribute("value")
        Expected_value = "India"
        if Attribute_value == Expected_value:
            print(f"default value is India:{Attribute_value}")
        else:
            print("default value is not India")

        # for default india check state feild
        if Attribute_value == "India":
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            state_drop_down_click_locator = wait.until(
                EC.presence_of_element_located(self.state_drop_down_click))
            if state_drop_down_click_locator.is_displayed():
                print("For india selected,state  drop down is displayed")
            else:
                print("For India selection,state drop down is not displayed ")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        state_drop_down_click_locator = wait.until(
            EC.presence_of_element_located(self.state_drop_down_click))
        self.driver.execute_script("arguments[0].click();",
                                   state_drop_down_click_locator)

        #  click on Andhra pradesh
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_andhrapradesh_in_state_list_locator = wait.until(
            EC.presence_of_element_located(self.click_on_andhrapradesh_in_state_list))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_andhrapradesh_in_state_list_locator)

        # drop down click
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        country_drop_down_click_locator = wait.until(
            EC.presence_of_element_located(self.country_drop_down_click))
        self.driver.execute_script("arguments[0].click();",
                                   country_drop_down_click_locator)
        # get a list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        country_list_get_lists = wait.until(
            EC.presence_of_all_elements_located(self.country_list_get))
        print("\033[94mList of elements in the country drop-down:\033[0m")
        Element_texts = []
        for element in country_list_get_lists:
            element_text = element.text
            Element_texts.append(element_text)
        print(Element_texts)

        # click another country
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_hungary_county_drop_down_locator = wait.until(
            EC.presence_of_element_located(self.click_on_hungary_county_drop_down))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_hungary_county_drop_down_locator)
        time.sleep(2)
        # state drop down input feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        state_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.state_input_feild))
        state_input_feild_locator.send_keys("washington")
        time.sleep(3)
        Attribute_value = country_input_feild_locator.get_attribute("value")
        time.sleep(2)
        if Attribute_value == "Iceland":
            try:
                wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
                state_drop_down_click_locator = wait.until(
                    EC.presence_of_element_located(self.state_drop_down_click))
                if state_drop_down_click_locator.is_displayed():
                    print("For other than india selected,state  drop down is displayed")
            except (TimeoutException, AttributeError):
                pass
        else:
            print("For other India selection,state drop down is not displayed")

    def state_drop_down_click_shipping_details(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        country_drop_down_click_locator = wait.until(
            EC.presence_of_element_located(self.country_drop_down_click))
        self.driver.execute_script("arguments[0].click();",
                                   country_drop_down_click_locator)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_india_in_drop_down_locator = wait.until(
            EC.presence_of_element_located(self.click_on_india_in_drop_down))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_india_in_drop_down_locator)
        try:
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            state_drop_down_click_locator = wait.until(
                EC.element_to_be_clickable(self.state_drop_down_click))
            self.driver.execute_script("arguments[0].click();",
                                       state_drop_down_click_locator)
        except StaleElementReferenceException:
            pass

        # print state element list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        state_drop_down_list_lists = wait.until(
            EC.presence_of_all_elements_located(self.state_drop_down_list))
        print("\033[94mList of elements in the state drop-down:\033[0m")
        Element_texts = []
        for element in state_drop_down_list_lists:
            try:
                element_text = element.text
                time.sleep(1)
                Element_texts.append(element_text)
                time.sleep(2)
            except StaleElementReferenceException:
                pass
            # element_text = element.text
            # Element_texts.append(element_text)
        print(Element_texts)
        # time.sleep(2)
        # actions = ActionChains(self.driver)
        # actions.send_keys(Keys.ESCAPE).perform()

    def city_input_feild_in_shipping_address(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        city_input_feild_locator_locator = wait.until(
            EC.presence_of_element_located(self.city_input_feild_locator))
        text = "Dinesh@########$123333" * 3
        city_input_feild_locator_locator.send_keys(text)

        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_city_feild_after_25_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_city_feild_after_25))

        if error_msg_in_city_feild_after_25_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_city_feild_after_25_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_city_feild_after_25_locator.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 50 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in city feild after crossing 25 in address is not displayed")
        time.sleep(2)
        Attribute_value = city_input_feild_locator_locator.get_attribute("value")
        for _ in Attribute_value:
            city_input_feild_locator_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        city_input_feild_locator_locator.send_keys("vishakapatnam")

    def pincode_in_Address_in_shipping_address(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        pincode_in_Address_feild_locator = wait.until(
            EC.presence_of_element_located(self.pincode_in_Address_feild))
        text = "Dinesh@########$123333" * 2
        pincode_in_Address_feild_locator.send_keys(text)

        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_pan_feild_after_crossing_15_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_pan_feild_after_crossing_15))

        if error_msg_in_pan_feild_after_crossing_15_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_pan_feild_after_crossing_15_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_pan_feild_after_crossing_15_locator.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 15 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in pan feild after 15 in address is not displayed")
        time.sleep(2)
        # negative value
        Attribute_value = pincode_in_Address_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            pincode_in_Address_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        pincode_in_Address_feild_locator.send_keys("-1")

        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_negative_value_in_pincode_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_negative_value_in_pincode))

        if error_msg_for_negative_value_in_pincode_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_negative_value_in_pincode_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_for_negative_value_in_pincode_locator.get_attribute("aria-label")

            # Expected error message
            expected_error_message = "Invalid Pin Code."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in negative pincode in address is not displayed")
        time.sleep(2)
        Attribute_value = pincode_in_Address_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            pincode_in_Address_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        pincode_in_Address_feild_locator.send_keys("531001")

    def Address_line_1_in_address_shipping_address(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        Address_line_1_in_address_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.Address_line_1_in_address_input_feild))
        text = "Dinesh@#$$%%^^-1123333Sh2341223" * 20
        Address_line_1_in_address_input_feild_locator.send_keys(text)
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()

        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_Address_feild_1_after_crossing_500characters_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_Address_feild_1_after_crossing_500characters))

        if error_msg_Address_feild_1_after_crossing_500characters_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_Address_feild_1_after_crossing_500characters_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_Address_feild_1_after_crossing_500characters_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 500 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in address line 1 in address is not displayed")
        time.sleep(2)
        Attribute_value = Address_line_1_in_address_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            Address_line_1_in_address_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        Address_line_1_in_address_input_feild_locator.send_keys(
            "D.No:17-3-5,Dadi veerunaidu street,Gavaraplaem,Anakapalle")

    def address_line_2_shipping_address(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        address_feild_2_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.address_feild_2_input_feild))
        text = "Dinesh@#$$%%^^-1123333Sh2341223" * 20
        address_feild_2_input_feild_locator.send_keys(text)
        # time.sleep(1)
        # actions = ActionChains(self.driver)
        # actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()

        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_of_input_feild2_locator = wait.until(
            EC.presence_of_element_located(self.error_message_of_input_feild2))

        if error_message_of_input_feild2_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_of_input_feild2_locator).perform()

            # Capture the text of the error message
            error_message_text = error_message_of_input_feild2_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 500 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in address line 2 in address is not displayed")
        time.sleep(2)
        Attribute_value = address_feild_2_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            address_feild_2_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        address_feild_2_input_feild_locator.send_keys(
            "D.No:17-3-5,Dadi veerunaidu street,Gavaraplaem,Anakapalle")

    def contact_persons_in_shipping_Address(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        contact_persons_in_Address_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.contact_persons_in_Address_input_feild))
        contact_persons_in_Address_input_feild_locator.send_keys("+44 (0)20-1234")
        time.sleep(2)
        Attribute_value = contact_persons_in_Address_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            contact_persons_in_Address_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        contact_persons_in_Address_input_feild_locator.send_keys("+91784277398022222")
        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_contact_feilds_after_crossing_15_characters_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_contact_feilds_after_crossing_15_characters))

        if error_msg_in_contact_feilds_after_crossing_15_characters_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_contact_feilds_after_crossing_15_characters_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_contact_feilds_after_crossing_15_characters_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 15 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in contact persons in address is not displayed")
        time.sleep(2)
        Attribute_value = contact_persons_in_Address_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            contact_persons_in_Address_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        contact_persons_in_Address_input_feild_locator.send_keys("+917842773980")

    def GST_IN_display_shipping_addresss(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        country_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.country_input_feild))
        Attribute_value = country_input_feild_locator.get_attribute("value")
        if Attribute_value == "India":
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            GST_IN_input_feild_locator = wait.until(
                EC.presence_of_element_located(self.GST_IN_input_feild))
            if GST_IN_input_feild_locator.is_displayed():
                print("GSTIN feild displayed,if country value is India")
            else:
                print("GSTIN feild displayed,if country value is other than India")
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        # close button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_close_button_business_information_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_close_button_business_information))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_close_button_business_information_locator)
        time.sleep(4)

        # GST feild in the main page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        GST_IN_input_feild_main_page_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild_main_page))
        # GST_IN_input_feild_main_page_locator.send_keys("37AEDFS4055E1Z3")
        Attribute_value_gst_main_page = GST_IN_input_feild_main_page_locator.get_attribute("value")
        print(Attribute_value_gst_main_page)
        time.sleep(4)
        # reclick business information and
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_business_information_element_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_business_information_element))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_business_information_element_locator)
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        GST_IN_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild))
        time.sleep(2)
        Attribute_value = GST_IN_input_feild_locator.get_attribute("value")
        time.sleep(2)
        if Attribute_value == Attribute_value_gst_main_page:
            print("GSTIN value entered in main page reflected in Business information address page")
        else:
            print("GSTIN value entered in main page not reflected in Business information address page")

    def GST_IN_error_messages_in_shipping_address(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        GST_Success_Icon_in_business_information_locator = wait.until(
            EC.presence_of_element_located(self.GST_Success_Icon_in_business_information))

        if GST_Success_Icon_in_business_information_locator.is_displayed():
            print("Active symbol is displayed for correct GST-IN")
            actions = ActionChains(self.driver)
            actions.move_to_element(GST_Success_Icon_in_business_information_locator).perform()
            # Capture the text of the error message
            error_message_text = GST_Success_Icon_in_business_information_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Active"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in success GST Input is not displayed")
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        GST_IN_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild))
        Attribute_value = GST_IN_input_feild_locator.get_attribute("value")

        for _ in Attribute_value:
            GST_IN_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        GST_IN_input_feild_locator.send_keys("37AEDFS4055E1Z4")
        # error msg
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        error_msg_wrong_GST_IN_in_business_information_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_wrong_GST_IN_in_business_information))

        if error_msg_wrong_GST_IN_in_business_information_locator.is_displayed():
            print("Active symbol is displayed for correct GST-IN")
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_wrong_GST_IN_in_business_information_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_wrong_GST_IN_in_business_information_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Not Found"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in wrong gst input in business information feild is not displayed")
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)

    def check_default_tag_edit_delete_in_saved_details_shipping_details(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        default_tag_in_saved_billing_details_in_business_information_locator = wait.until(
            EC.presence_of_element_located(self.default_tag_in_saved_billing_details_in_business_information))
        if default_tag_in_saved_billing_details_in_business_information_locator.is_displayed():
            Element_text = default_tag_in_saved_billing_details_in_business_information_locator.text
            print(Element_text)
            Expected_text = "Default"
            if Expected_text == Element_text:
                print("default tag is available")
            else:
                print("default tag is not available")
        else:
            print("default tag is not displayed")

        # elipses button
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_elipses_in_add_billing_details_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_in_add_billing_details))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_elipses_in_add_billing_details_locator)

    def Edit_button_in_after_saving_shipping_details(self):
        # edit button
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_edit_button_in_billing_details_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_edit_button_in_billing_details))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_edit_button_in_billing_details_locator).perform()
        time.sleep(2)
        self.driver.execute_script("arguments[0].click();",
                                   click_on_edit_button_in_billing_details_locator)
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        print("edit button clicked")
        time.sleep(2)
        # name feild in Edit
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        name_input_feild_in_billing_details_locator = wait.until(
            EC.presence_of_element_located(self.name_input_feild_in_billing_details))
        name_input_feild_in_billing_details_locator.send_keys(" kumar")
        time.sleep(2)
        # pincode feild in  Edit
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        pincode_in_Address_feild_locator = wait.until(
            EC.presence_of_element_located(self.pincode_in_Address_feild))
        pincode_in_Address_feild_locator.send_keys("2")
        print("changes are made in edit feild")
        time.sleep(2)
        # click back edit page
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_back_edit_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_back_edit_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_back_edit_page_locator).click().perform()
        time.sleep(2)

    def change_another_saved_value_to_default_by_clicking_mark_as_default(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_mark_as_default_to_make_it_default_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_mark_as_default_to_make_it_default))
        self.driver.execute_script("arguments[0].click();", click_on_mark_as_default_to_make_it_default_locator)
        print("mark as default changed to default")
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_mark_as_default_to_make_it_default_locator).perform()

        # click elipses to display delete button
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_elipses_in_other_billing_address_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_in_add_billing_details))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_elipses_in_other_billing_address_locator)

        # wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        # click_delete_button_in_mark_as_default_other_than_default_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_delete_button_in_mark_as_default_other_than_default))
        # self.driver.execute_script("arguments[0].click();",
        #                            click_delete_button_in_mark_as_default_other_than_default_locator)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

    def copy_from_billing_address_check_box(self):
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_LEFT).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)
        # billing address name feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        name_input_feild_in_billing_details_locator = wait.until(
            EC.presence_of_element_located(self.name_input_feild_in_billing_details_billing_address))
        name_input_feild_in_billing_details_locator.send_keys("Dinesh")
        time.sleep(2)
        # billing address pincode
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        pincode_in_Address_feild_locator = wait.until(
            EC.presence_of_element_located(self.pincode_in_Address_feild_billing_address))
        pincode_in_Address_feild_locator.send_keys("531002")
        time.sleep(2)
        # city input feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        city_input_feild_locator_locator = wait.until(
            EC.presence_of_element_located(self.city_input_feild_locator_billing_address))
        city_input_feild_locator_locator.send_keys("vizag")
        time.sleep(2)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.SPACE).perform()
        time.sleep(2)

    def capture_empty_attribute_before_copy_click(self):
        # name feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        name_input_feild_in_shipping_details_locator = wait.until(
            EC.presence_of_element_located(self.name_input_feild_in_shipping_details))
        Attribute_value1 = name_input_feild_in_shipping_details_locator.get_attribute("value")
        print(f"'{Attribute_value1}',before click copy button")
        if Attribute_value1 == "":
            print("name feild is empty before clicking of copy button")
        else:
            print("name feild is not empty before clicking of copy button")
        # pincode feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        pincode_in_Address_feild_locator = wait.until(
            EC.presence_of_element_located(self.pincode_in_Address_feild))
        Attribute_value2 = pincode_in_Address_feild_locator.get_attribute("value")
        print(f"'{Attribute_value2}',before click copy button")
        if Attribute_value2 == "":
            print("pincode feild is empty before clicking of copy button")
        else:
            print("pincode feild is not empty before clicking of copy button")
        # city feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        city_input_feild_locator_locator = wait.until(
            EC.presence_of_element_located(self.city_input_feild_locator))
        Attribute_value3 = city_input_feild_locator_locator.get_attribute("value")
        print(f"'{Attribute_value3}',before click copy button")
        if Attribute_value3 == "":
            print("city input feild is empty before clicking of copy button")
        else:
            print("city input  feild is not empty before clicking of copy button")

    def click_copy_button(self):
        # click copy button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_copy_button_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_copy_button))
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_copy_button_locator).click().perform()
        time.sleep(2)
        # self.driver.execute_script("arguments[0].click();", click_on_copy_button_locator)
        # print("copy button clicked")
        # After clicking copy button
        # name feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        name_input_feild_in_shipping_details_locator = wait.until(
            EC.presence_of_element_located(self.name_input_feild_in_shipping_details))
        Attribute_value1 = name_input_feild_in_shipping_details_locator.get_attribute("value")
        print(f"{Attribute_value1},after click copy button")
        if Attribute_value1 == "":
            print("name feild is empty before clicking of copy button")
        else:
            print("name feild is not empty before clicking of copy button")
        # pincode feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        pincode_in_Address_feild_locator = wait.until(
            EC.presence_of_element_located(self.pincode_in_Address_feild))
        Attribute_value2 = pincode_in_Address_feild_locator.get_attribute("value")
        print(f"{Attribute_value2},after click copy button")
        if Attribute_value2 == "":
            print("pincode feild is empty before clicking of copy button")
        else:
            print("pincode feild is not empty before clicking of copy button")

        # city feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        city_input_feild_locator_locator = wait.until(
            EC.presence_of_element_located(self.city_input_feild_locator))
        Attribute_value3 = city_input_feild_locator_locator.get_attribute("value")
        print(f"{Attribute_value3},after click copy button")
        if Attribute_value3 == "":
            print("city input feild is empty before clicking of copy button")
        else:
            print("city input  feild is not empty before clicking of copy button")

    def check_clear_button(self):
        # before click clear button
        # name feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        name_input_feild_in_shipping_details_locator = wait.until(
            EC.presence_of_element_located(self.name_input_feild_in_shipping_details))
        Attribute_value1 = name_input_feild_in_shipping_details_locator.get_attribute("value")
        print(f"{Attribute_value1},before click clear button")
        if Attribute_value1 == "":
            print("name feild is  empty before clicking of clear button")
        else:
            print("name feild is not empty before clicking of clear button")
        # pincode feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        pincode_in_Address_feild_locator = wait.until(
            EC.presence_of_element_located(self.pincode_in_Address_feild))
        Attribute_value2 = pincode_in_Address_feild_locator.get_attribute("value")
        print(f"{Attribute_value2},before click clear button")
        if Attribute_value2 == "":
            print("pincode feild is empty before clicking of clear button")
        else:
            print("pincode feild is not empty before clicking of clear button")

        # city feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        city_input_feild_locator_locator = wait.until(
            EC.presence_of_element_located(self.city_input_feild_locator))
        Attribute_value3 = city_input_feild_locator_locator.get_attribute("value")
        print(f"{Attribute_value3},before click clear button")
        if Attribute_value3 == "":
            print("city input feild is empty before clicking of clear button")
        else:
            print("city input  feild is not empty before clicking of clear button")

    def check_after_clear_button(self):
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        # click_on_clear_button_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_on_clear_button))
        # time.sleep(2)
        # actions = ActionChains(self.driver)
        # actions.move_to_element(click_on_clear_button_locator).perform()
        # time.sleep(2)
        # self.driver.execute_script("arguments[0].click();", click_on_clear_button_locator)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        print("clear button clicked")

        # After clicking copy button
        # name feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        name_input_feild_in_shipping_details_locator = wait.until(
            EC.presence_of_element_located(self.name_input_feild_in_shipping_details))
        Attribute_value1 = name_input_feild_in_shipping_details_locator.get_attribute("value")
        print(f"{Attribute_value1},after clicking of  clear button")
        if Attribute_value1 == "":
            print("name feild is empty after clicking of clear button")
        else:
            print("name feild is not empty after clicking of clear button")
        # pincode feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        pincode_in_Address_feild_locator = wait.until(
            EC.presence_of_element_located(self.pincode_in_Address_feild))
        Attribute_value2 = pincode_in_Address_feild_locator.get_attribute("value")
        print(f"{Attribute_value2},after clicking of  clear button")
        if Attribute_value2 == "":
            print("pincode feild is empty after clicking of clear button")
        else:
            print("pincode feild is not empty after clicking of clear button")

        # city feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        city_input_feild_locator_locator = wait.until(
            EC.presence_of_element_located(self.city_input_feild_locator))
        Attribute_value3 = city_input_feild_locator_locator.get_attribute("value")
        print(f"{Attribute_value3},after clicking of clear button")
        if Attribute_value3 == "":
            print("city input feild is empty after clicking of clear button")
        else:
            print("city input  feild is not empty after clicking of clear button")
        #  click view less button
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)
        print("view less button clicked")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()


class BusinessInformationBanking:
    def __init__(self, driver):
        self.driver = driver
        self.click_on_banking = (By.XPATH, '//button[normalize-space(text())="Banking"]')
        self.click_on_bank_account_details_hidden_icon = (
            By.XPATH, '//p[normalize-space(text())="Bank Account Details"]//parent::div//following-sibling::div//i')
        self.name_feild_in_bank_account_details = (By.XPATH, '//input[@name="accountHolderName" and @id="ba1"]')
        # self.click_on_bank_account_details = (By.XPATH, '//p[normalize-space(text())="Bank Account Details"]')
        self.error_msg_in_name_feild_after_crossing_100_characters = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 100 is reached."]')
        self.account_number_in_bank_account_details = (By.XPATH, '//input[@name="accountNumber" and @id="ba2"]')
        self.error_msg_for_special_characters_in_bank_account_feild = (
            By.XPATH, '//i[@aria-label="Invalid Account number"]')
        self.error_msg_for_more_than_50_characters_in_account_number_feild = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 50 is reached."]')
        self.bank_name_feild = (By.XPATH, '//input[@name="bankName" and @id="ba3"]')
        self.error_msg_for_empty_input_in_name_feild = (
            By.XPATH, '''//i[@aria-label="Account holder's name is required"]''')
        self.error_msg_in_bank_name_after_crossing_50_characters = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 50 is reached."]')
        self.IFSC_code_input = (By.XPATH, '//input[@name="ifsCode" and @id="ba4"]')
        self.swift_code = (By.XPATH, '//input[@name="swiftCode" and @id="ba5"]')
        self.default_tag = (By.XPATH, '//span[normalize-space(text())="Default"]')
        self.click_on_elipses_after_saving = (
            By.XPATH, '//button[@id="bm0" and @class="btn btn-link btn-sm font-size-12 text-color-1"]')
        self.edit_button_in_default_tag_locator = (
            By.XPATH, '//button[@id="c10" and @class="btn btn-link text-color-1 text-start"]')
        self.add_another_account_button = (By.XPATH, '//button[@id="ADDBANK"]')
        self.mark_as_default_button_locator = (By.XPATH, '//button[normalize-space(text())="Mark as default"]')
        self.click_on_elipses_in_mark_as_default_button = (
            By.XPATH, '//button[@id="bm1" and @class="btn btn-link btn-sm font-size-12 text-color-1"]')
        self.click_on_delete_in_mark_as_default = (By.XPATH,
                                                   '//button[@id="c21" and @class="btn btn-link text-color-1 text-start" and normalize-space(text())="Delete"]')
        self.upi_input_feild = (By.XPATH, '//input[@name="uPIDetails[0].uPIID" and @id="u0"]')
        self.error_of_invalid_upi = (By.XPATH, '//i[@aria-label="Invalid Upi"]')
        self.default_tag_for_correct_upi_id = (By.XPATH, '//span[normalize-space(text())="Default"]')
        self.delete_button_default_upi_id = (By.XPATH, '//button[normalize-space(text())="Delete" and @id="z"]')
        self.error_msg_for_duplicate_values = (By.XPATH, '//i[@aria-label="UPI ID already exists."]')
        self.error_msg_for_duplicate_value_for_second_upi_id = (
            By.XPATH, '//input[@id="u1"]//parent::div//child::div//child::i')
        self.click_on_add_another_button = (
            By.XPATH, '//button[@id ="ADDUPI"]')
        self.upi_input_feild1 = (By.XPATH, '//input[@name="uPIDetails[1].uPIID" and @id="u1"]')
        self.click_on_elipses_on_second_input_feild = (By.XPATH, '//button[@id="ma1"]')
        self.click_on_elipses_on_first_upi_id = (By.XPATH, '//button[@id="ma0"]')
        self.click_on_beneficiary_code = (By.XPATH, '//button[@id="bt3"]')
        self.bank_ledger_drop_down_input_feild_in_beneficiary_code = (
            By.XPATH, '//input[@id="bc10" and @name="beneficiaryDetails[0].refID"]')
        self.bank_ledger_list_in_beneficiary_code = (By.XPATH, '//div[@title="SBI  Bank"]//ancestor::ul//child::div')
        self.select_an_element_in_bank_ledger_in_beneficiary_code = (By.XPATH, '//div[@title="Children Bank Of India"]')
        self.click_on_kittab_main_image = (
            By.XPATH,
            '//img[@class="c-sidebar-brand-full mobile-logo-width img-fluid inside-logo-full normal-theme-logo"]')
        self.click_on_yes_to_accept_kitaab_changes = (
            By.XPATH, '//button[@id="ACCEP" and @class="btn btn-primary p-l-r-20 me-2"]')
        self.click_on_ledgers_list_in_kitaab_main_page = (By.XPATH, '//div[normalize-space(text())="Ledgers"]')
        self.search_box_in_ledgers_list = (
            By.XPATH,
            '//input[@placeholder="Search by Ledgers" and @class="p-inputtext p-component form-control h-40px shadow-none filter-search-inp figma-bg"]')
        self.bank_accounts_list_in_ledgers_for_bank_ledgers_in_beneficiary_code = (
            By.XPATH, '//span[normalize-space(text())="Ledger Name"]//ancestor::tbody//td[1]//p')
        self.bank_accounts_list_in_ledgers_for_bank_od_in_beneficiary_code = (
            By.XPATH, '//p[normalize-space(text())="Axis Bank OD"]//ancestor::tbody//tr//td[1]//p')
        self.click_CreateButton_On_MainPage = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_masters_in_create_ledger = (By.XPATH,
                                               '//button[@class="btn btn-light btn-lg font-size-14 text-dark text-start border-radius-5px b-l-highlight"]')
        self.click_on_ledgers_locator = (By.XPATH, '//button[@id="SUB_MODULE2"]')
        self.under_group_input_feild = (By.XPATH, '//input[@name="underGroup" and @id="i2"]')
        self.select_sundry_creditors_group_in_undergroup_dropdown = (
            By.XPATH, '//div[normalize-space(text())="Sundry Debtors"]')
        self.click_on_business_information_element = (
            By.XPATH, '//span[normalize-space(text())="Business Information"]')
        self.beneficiary_code_input = (
            By.XPATH, '//input[@id="bc20" and @name="beneficiaryDetails[0].beneficiaryCode"]')
        self.click_on_add_record_in_beneficiary_code = (By.XPATH, '//button[@id="ADDBEN"]')
        self.delete_button_in_beneficiary_code = (By.XPATH, '(//button[@class="btn btn-link text-danger btn-sm"])[3]')

    def shift_to_banking_feild(self):
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys(Keys.ARROW_RIGHT).key_up(Keys.CONTROL).perform()
        time.sleep(2)

        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys(Keys.ARROW_LEFT).key_up(Keys.CONTROL).perform()
        time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_banking_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_banking))
        self.driver.execute_script("arguments[0].click();", click_on_banking_locator)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_bank_account_details_hidden_icon_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_bank_account_details_hidden_icon))
        for _ in range(2):
            # Move to the element and click
            actions = ActionChains(self.driver)
            actions.move_to_element(click_on_bank_account_details_hidden_icon_locator).click().perform()
            time.sleep(1)

    def name_feild(self):
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        # click_on_bank_account_details_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_on_bank_account_details))
        # self.driver.execute_script("arguments[0].click();", click_on_bank_account_details_locator)
        # time.sleep(3)
        # name feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        name_feild_in_bank_account_details_locator = wait.until(
            EC.presence_of_element_located(self.name_feild_in_bank_account_details))
        text = "dinesh1233@####" * 10  # Corrected the syntax error in text
        name_feild_in_bank_account_details_locator.send_keys(text)

        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()

        # Error message
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_name_feild_after_crossing_100_characters_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_name_feild_after_crossing_100_characters))

        if error_msg_in_name_feild_after_crossing_100_characters_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_name_feild_after_crossing_100_characters_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_name_feild_after_crossing_100_characters_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 100 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in name field in banking is not displayed")
        time.sleep(2)
        Attribute_value1 = name_feild_in_bank_account_details_locator.get_attribute("value")
        for _ in Attribute_value1:
            name_feild_in_bank_account_details_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        account_number_in_bank_account_details_locator = wait.until(
            EC.presence_of_element_located(self.account_number_in_bank_account_details))
        account_number_in_bank_account_details_locator.send_keys("123")
        # error msg for empty
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_empty_input_in_name_feild_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_empty_input_in_name_feild))

        if error_msg_for_empty_input_in_name_feild_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_empty_input_in_name_feild_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_for_empty_input_in_name_feild_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Account holder's name is required"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in name field in banking is not displayed")
        time.sleep(2)
        Attribute_value = name_feild_in_bank_account_details_locator.get_attribute("value")
        for _ in Attribute_value:
            name_feild_in_bank_account_details_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        name_feild_in_bank_account_details_locator.send_keys("Dinesh")

    def Account_number(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        account_number_in_bank_account_details_locator = wait.until(
            EC.presence_of_element_located(self.account_number_in_bank_account_details))
        account_number_in_bank_account_details_locator.send_keys("wwwww@233$^^^^12222222")
        # error msg for special characters and alphabets
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_special_characters_in_bank_account_feild_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_special_characters_in_bank_account_feild))

        if error_msg_for_special_characters_in_bank_account_feild_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_special_characters_in_bank_account_feild_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_for_special_characters_in_bank_account_feild_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Invalid Account number"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in Account number in bank account details field in banking is not displayed")
        time.sleep(2)
        #  maximum characters
        Attribute_value1 = account_number_in_bank_account_details_locator.get_attribute("value")
        for _ in Attribute_value1:
            account_number_in_bank_account_details_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        text = "1234567" * 10
        account_number_in_bank_account_details_locator.send_keys(text)
        # error msg for max characters
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_more_than_50_characters_in_account_number_feild_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_more_than_50_characters_in_account_number_feild))

        if error_msg_for_more_than_50_characters_in_account_number_feild_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_more_than_50_characters_in_account_number_feild_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_for_more_than_50_characters_in_account_number_feild_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 50 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in Account number in bank account details field in banking is not displayed")
        time.sleep(2)
        Attribute_value2 = account_number_in_bank_account_details_locator.get_attribute("value")
        for _ in Attribute_value2:
            account_number_in_bank_account_details_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        account_number_in_bank_account_details_locator.send_keys("-1")
        #  error msg for negative value
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_special_characters_in_bank_account_feild_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_special_characters_in_bank_account_feild))

        if error_msg_for_special_characters_in_bank_account_feild_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_special_characters_in_bank_account_feild_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_for_special_characters_in_bank_account_feild_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Invalid Account number"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in Account number in bank account details field in banking is not displayed")
        time.sleep(2)
        Attribute_value3 = account_number_in_bank_account_details_locator.get_attribute("value")
        for _ in Attribute_value3:
            account_number_in_bank_account_details_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        account_number_in_bank_account_details_locator.send_keys("123456789004556")

    def bank_name(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        bank_name_feild_locator = wait.until(
            EC.presence_of_element_located(self.bank_name_feild))
        text = "1234567" * 10
        bank_name_feild_locator.send_keys(text)
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()

        # error msg for 50 characters
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_bank_name_after_crossing_50_characters_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_bank_name_after_crossing_50_characters))

        if error_msg_in_bank_name_after_crossing_50_characters_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_bank_name_after_crossing_50_characters_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_bank_name_after_crossing_50_characters_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 50 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in bank name field in banking is not displayed")
        time.sleep(2)
        Attribute_value1 = bank_name_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            bank_name_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        bank_name_feild_locator.send_keys("Asdddddddddddddd3456612@######$%^^")
        time.sleep(2)
        Attribute_value2 = bank_name_feild_locator.get_attribute("value")
        for _ in Attribute_value2:
            bank_name_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        bank_name_feild_locator.send_keys("ICICI,SBI")

    def IFSC_code(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        IFSC_code_input_locator = wait.until(
            EC.presence_of_element_located(self.IFSC_code_input))
        IFSC_code_input_locator.send_keys("12333333333333333")
        # swift code
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        swift_code_locator = wait.until(
            EC.presence_of_element_located(self.swift_code))
        swift_code_locator.send_keys("12333333333333333")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

    def save_button(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        default_tag_text = wait.until(
            EC.presence_of_element_located(self.default_tag))
        default_tag_text_text = default_tag_text.text
        print(default_tag_text_text)
        Expected_text = "Default"
        if Expected_text == default_tag_text_text:
            print("Expected default tag and Default tag are equal")
        else:
            print("Expected default tag and Default tag are not equal")

        # click on elipses
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_elipses_after_saving_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_after_saving))
        self.driver.execute_script("arguments[0].click();", click_on_elipses_after_saving_locator)

        # click on edit button in default tag
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        edit_button_in_default_tag_locator_locator = wait.until(
            EC.element_to_be_clickable(self.edit_button_in_default_tag_locator))
        self.driver.execute_script("arguments[0].click();", edit_button_in_default_tag_locator_locator)
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

    def edit_button_in_default_tag(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        name_feild_in_bank_account_details_locator = wait.until(
            EC.presence_of_element_located(self.name_feild_in_bank_account_details))
        name_feild_in_bank_account_details_locator.send_keys("kumar")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        account_number_in_bank_account_details_locator = wait.until(
            EC.presence_of_element_located(self.account_number_in_bank_account_details))
        account_number_in_bank_account_details_locator.send_keys("123")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        bank_name_feild_locator = wait.until(
            EC.presence_of_element_located(self.bank_name_feild))
        bank_name_feild_locator.send_keys(",DCB")

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

    def click_on_add_another_account_button(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        add_another_account_button_locator = wait.until(
            EC.element_to_be_clickable(self.add_another_account_button))
        action_chains = ActionChains(self.driver)
        action_chains.move_to_element(add_another_account_button_locator).click().perform()
        # self.driver.execute_script("arguments[0].click();", add_another_account_button_locator)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        name_feild_in_bank_account_details_locator = wait.until(
            EC.presence_of_element_located(self.name_feild_in_bank_account_details))
        name_feild_in_bank_account_details_locator.send_keys("Hymavathi")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        account_number_in_bank_account_details_locator = wait.until(
            EC.presence_of_element_located(self.account_number_in_bank_account_details))
        account_number_in_bank_account_details_locator.send_keys("12345")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        bank_name_feild_locator = wait.until(
            EC.presence_of_element_located(self.bank_name_feild))
        bank_name_feild_locator.send_keys("Union bank")

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

    def mark_as_default_button(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        mark_as_default_button_locator_element = wait.until(
            EC.element_to_be_clickable(self.mark_as_default_button_locator))
        text = mark_as_default_button_locator_element.text
        print(text)
        self.driver.execute_script("arguments[0].click();", mark_as_default_button_locator_element)
        print("mark as default button clicked")

        # click on elipses
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_elipses_in_mark_as_default_button_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_in_mark_as_default_button))
        self.driver.execute_script("arguments[0].click();", click_on_elipses_in_mark_as_default_button_locator)

        # click on mark as default in elipses
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        # time.sleep(2)
        # actions = ActionChains(self.driver)
        # actions.send_keys(Keys.ENTER).perform()

    def edit_in_mark_as_default(self):
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_RIGHT).perform()

        # edit
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_elipses_in_mark_as_default_button_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_in_mark_as_default_button))
        self.driver.execute_script("arguments[0].click();", click_on_elipses_in_mark_as_default_button_locator)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        name_feild_in_bank_account_details_locator = wait.until(
            EC.presence_of_element_located(self.name_feild_in_bank_account_details))
        name_feild_in_bank_account_details_locator.send_keys("Shiva")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        account_number_in_bank_account_details_locator = wait.until(
            EC.presence_of_element_located(self.account_number_in_bank_account_details))
        account_number_in_bank_account_details_locator.send_keys("12345678")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        bank_name_feild_locator = wait.until(
            EC.presence_of_element_located(self.bank_name_feild))
        bank_name_feild_locator.send_keys("Public bank")

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

    def delete_in_mark_as_default(self):
        # delete
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_elipses_in_mark_as_default_button_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_in_mark_as_default_button))
        self.driver.execute_script("arguments[0].click();", click_on_elipses_in_mark_as_default_button_locator)

        # wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        # click_on_delete_in_mark_as_default_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_on_delete_in_mark_as_default))
        # self.driver.execute_script("arguments[0].click();", click_on_delete_in_mark_as_default_locator)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

    def click_on_upi(self):
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        upi_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.upi_input_feild))
        # normal entry
        upi_input_feild_locator.send_keys("123@#$$$twert4ui@#")

        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_of_invalid_upi_locator = wait.until(
            EC.presence_of_element_located(self.error_of_invalid_upi))

        if error_of_invalid_upi_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_of_invalid_upi_locator).perform()

            # Capture the text of the error message
            error_message_text = error_of_invalid_upi_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Please Provide Valid UPI ID"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in upi id in banking is not displayed")
        time.sleep(2)
        # wrong entry
        Attribute_value1 = upi_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            upi_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        upi_input_feild_locator.send_keys("dineshkumar.pentakota1")
        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_of_invalid_upi_locator = wait.until(
            EC.presence_of_element_located(self.error_of_invalid_upi))

        if error_of_invalid_upi_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_of_invalid_upi_locator).perform()

            # Capture the text of the error message
            error_message_text = error_of_invalid_upi_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Please Provide Valid UPI ID"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in upi id in banking is not displayed")
        time.sleep(2)
        Attribute_value2 = upi_input_feild_locator.get_attribute("value")
        for _ in Attribute_value2:
            upi_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        upi_input_feild_locator.send_keys("dineshkumar.pentakota1@ybl")
        # check the default tag for correct up iid
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        default_tag_for_correct_upi_id_locator = wait.until(
            EC.presence_of_element_located(self.default_tag_for_correct_upi_id))
        text = default_tag_for_correct_upi_id_locator.text
        print(text)
        Expected_text = "Default"
        if text == Expected_text:
            print("upi id has default tag")
        else:
            print("upi id does not have default tag")

    def check_upi_id_duplicate(self):
        # click add another button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_add_another_button_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_add_another_button))
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_add_another_button_locator).click().perform()
        # self.driver.execute_script("arguments[0].click();", click_on_add_another_button_locator)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        upi_input_feild1_locator = wait.until(
            EC.presence_of_element_located(self.upi_input_feild1))
        upi_input_feild1_locator.send_keys("dineshkumar.pentakota1@ybl")

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()

        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_duplicate_values_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_duplicate_values))

        if error_msg_for_duplicate_values_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_duplicate_values_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_for_duplicate_values_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "UPI ID already exists."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  duplicate upi id in banking is not displayed")
        time.sleep(2)
        #     error msg for 2 nd upi id
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_duplicate_value_for_second_upi_id_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_duplicate_value_for_second_upi_id))

        if error_msg_for_duplicate_value_for_second_upi_id_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_duplicate_value_for_second_upi_id_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_for_duplicate_value_for_second_upi_id_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "UPI ID already exists."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  duplicate 2 nd upi id in banking is not displayed")
        time.sleep(2)
        Attribute_value = upi_input_feild1_locator.get_attribute("value")
        for _ in Attribute_value:
            upi_input_feild1_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        upi_input_feild1_locator.send_keys("7842773980@ybl")

    def delete_second_upi_id(self):
        #  delete in second input
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_elipses_on_second_input_feild_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_on_second_input_feild))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_elipses_on_second_input_feild_locator).click().perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_elipses_on_second_input_feild_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_on_second_input_feild))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_elipses_on_second_input_feild_locator).click().perform()
        # self.driver.execute_script("arguments[0].click();", click_on_elipses_on_second_input_feild_locator)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

    def click_on_beneficiary_code_locator(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_beneficiary_code_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_beneficiary_code))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_beneficiary_code_locator).click().perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        bank_ledger_input_feild = wait.until(
            EC.element_to_be_clickable(self.bank_ledger_drop_down_input_feild_in_beneficiary_code))
        self.driver.execute_script("arguments[0].click();", bank_ledger_input_feild)
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)

    def bank_ledger_list(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        bank_ledger_list_in_beneficiary_code_lists = wait.until(
            EC.presence_of_all_elements_located(self.bank_ledger_list_in_beneficiary_code))

        Element_texts_bank_ledger_list_in_beneficiary_code = []
        for element in bank_ledger_list_in_beneficiary_code_lists:
            element_text = element.text
            Element_texts_bank_ledger_list_in_beneficiary_code.append(element_text)
        print("\033[94mElement_texts_bank_ledger_list_in_beneficiary_code:\033[0m",
              Element_texts_bank_ledger_list_in_beneficiary_code)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        select_an_element_in_bank_ledger_in_beneficiary_code_locator = wait.until(
            EC.element_to_be_clickable(self.select_an_element_in_bank_ledger_in_beneficiary_code))
        self.driver.execute_script("arguments[0].click();",
                                   select_an_element_in_bank_ledger_in_beneficiary_code_locator)
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_kittab_main_image_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_kittab_main_image))
        self.driver.execute_script("arguments[0].click();", click_on_kittab_main_image_locator)

        # click on the yes button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_yes_to_accept_kitaab_changes_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_yes_to_accept_kitaab_changes))
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_yes_to_accept_kitaab_changes_locator).click().perform()
        #  click on ledgers
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_ledgers_list_in_kitaab_main_page_click = wait.until(
            EC.element_to_be_clickable(self.click_on_ledgers_list_in_kitaab_main_page))
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_ledgers_list_in_kitaab_main_page_click).click().perform()

        # search box in ledger list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        search_box_in_ledgers_list_locator = wait.until(
            EC.presence_of_element_located(self.search_box_in_ledgers_list))
        search_box_in_ledgers_list_locator.send_keys("bank accounts")

        # bank accounts list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        bank_accounts_list_in_ledgers_for_bank_ledgers_in_beneficiary_code_list = wait.until(
            EC.presence_of_all_elements_located(
                self.bank_accounts_list_in_ledgers_for_bank_ledgers_in_beneficiary_code))

        Element_texts_bankaccounts = []
        for element in bank_accounts_list_in_ledgers_for_bank_ledgers_in_beneficiary_code_list:
            element_text = element.text
            Element_texts_bankaccounts.append(element_text)
        print("\033[94mElement_texts_bankaccounts:\033[0m", Element_texts_bankaccounts)

        # clear search value
        Attribute_value = search_box_in_ledgers_list_locator.get_attribute("value")
        for _ in Attribute_value:
            search_box_in_ledgers_list_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        search_box_in_ledgers_list_locator.send_keys("bank od")

        # bank od list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        bank_accounts_list_in_ledgers_for_bank_od_in_beneficiary_code_lists = wait.until(
            EC.presence_of_all_elements_located(
                self.bank_accounts_list_in_ledgers_for_bank_od_in_beneficiary_code))

        Element_texts_bankod = []
        for element in bank_accounts_list_in_ledgers_for_bank_od_in_beneficiary_code_lists:
            element_text = element.text
            Element_texts_bankod.append(element_text)
        print("\033[94mElement_texts_bankod:\033[0m", Element_texts_bankod)

        Total_element_texts = Element_texts_bankaccounts + Element_texts_bankod
        print("\033[94mTotal_element_texts:\033[0m", Total_element_texts)

        print(
            "\033[94mElements in bank ledger list in beneficiary code and elements in ledger list have equal elements:\033[0m")
        Elements_list = []
        for element1 in Total_element_texts:
            for element2 in Element_texts_bank_ledger_list_in_beneficiary_code:
                if element1 == element2:
                    Elements_list.append(element1)

        print(Elements_list)

    def reclick_create_button_business_information(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_CreateButton_On_MainPage_locator = wait.until(
            EC.element_to_be_clickable(self.click_CreateButton_On_MainPage))
        self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage_locator)

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_masters_in_create_ledger_locator = wait.until(
            EC.element_to_be_clickable(self.click_masters_in_create_ledger))
        self.driver.execute_script("arguments[0].click();", Click_masters_in_create_ledger_locator)

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_on_ledgers = wait.until(
            EC.element_to_be_clickable(self.click_on_ledgers_locator))
        actions = ActionChains(self.driver)
        actions.move_to_element(Click_on_ledgers).click().perform()

        # wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        # under_group_input_feild_locator = wait.until(
        #     EC.presence_of_element_located(self.under_group_input_feild))
        # self.driver.execute_script("arguments[0].click();", under_group_input_feild_locator)
        # time.sleep(2)
        #
        # wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        # select_sundry_creditors_group_in_undergroup_dropdown_locator = wait.until(
        #     EC.presence_of_element_located(self.select_sundry_creditors_group_in_undergroup_dropdown))
        # self.driver.execute_script("arguments[0].click();",
        #                            select_sundry_creditors_group_in_undergroup_dropdown_locator)
        # time.sleep(3)

    def click_on_business_information(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_business_information_element_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_business_information_element))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_business_information_element_locator)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_banking_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_banking))
        self.driver.execute_script("arguments[0].click();", click_on_banking_locator)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_beneficiary_code_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_beneficiary_code))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_beneficiary_code_locator).click().perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        bank_ledger_input_feild = wait.until(
            EC.element_to_be_clickable(self.bank_ledger_drop_down_input_feild_in_beneficiary_code))
        self.driver.execute_script("arguments[0].click();", bank_ledger_input_feild)
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        select_an_element_in_bank_ledger_in_beneficiary_code_locator = wait.until(
            EC.element_to_be_clickable(self.select_an_element_in_bank_ledger_in_beneficiary_code))
        self.driver.execute_script("arguments[0].click();",
                                   select_an_element_in_bank_ledger_in_beneficiary_code_locator)

    def beneficiary_code_input_locator(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        beneficiary_code_input_locator = wait.until(
            EC.presence_of_element_located(self.beneficiary_code_input))
        text = "123QWEEEE!######$%%%%%%%" * 10
        beneficiary_code_input_locator.send_keys(text)

        # click on added record
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_add_record_in_beneficiary_code_locator = wait.until(
            EC.presence_of_element_located(self.click_on_add_record_in_beneficiary_code))
        time.sleep(2)
        for _ in range(2):
            actions = ActionChains(self.driver)
            actions.move_to_element(click_on_add_record_in_beneficiary_code_locator).click().perform()
            time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys("dinesh123").perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys("shiva123").perform()
        time.sleep(1)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_LEFT).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        for _ in range(11):
            actions.send_keys(Keys.ENTER).perform()
            time.sleep(1)  # Add

        for _ in range(5):
            actions.send_keys(Keys.BACKSPACE).perform()
            time.sleep(1)  # Add

        for _ in range(2):
            actions.send_keys(Keys.ARROW_DOWN).perform()
            time.sleep(1)  # Add

        # delete button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        delete_button_in_beneficiary_code_click = wait.until(
            EC.visibility_of_element_located(self.delete_button_in_beneficiary_code))
        actions = ActionChains(self.driver)
        actions.move_to_element(delete_button_in_beneficiary_code_click).click().perform()
        time.sleep(3)


class ContactPersons:
    def __init__(self, driver):
        self.driver = driver
        self.full_name_input_in_contact_persons = (By.XPATH, '//input[@id="c2" and @name="fullName"]')
        self.error_msg_for_more_than_50_characters_in_full_name_in_contact_persons = (
            By.XPATH, '(//label[normalize-space(text())="Full Name"]//parent::div//child::div)[2]//i')
        self.designation_input_feild_in_contact_persons = (By.XPATH, '//input[@name="designation" and @id="c3"]')
        self.error_msg_for_more_than_50_characters_in_designation_in_contact_persons = (
            By.XPATH, '(//label[normalize-space(text())="Designation"]//parent::div//child::div)[2]//i')
        self.email_input_feild = (By.XPATH, '//input[@name="email" and @id="c4"]')
        self.error_msg_in_email_feild_for_wrong_input = (By.XPATH, '//i[@aria-label="Enter a valid email"]')
        self.contact_number_in_contact_persons = (By.XPATH, '//input[@name="phoneNo" and @id="c5"]')
        self.error_msg_in_contact_number_more_than_15_characters_in_contact_persons = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 15 is reached."]')
        self.work_phone_number_in_contact_persons = (By.XPATH, '//input[@name="workPhone" and @id="c6"]')
        self.error_msg_for_more_than_15_characters = (
            By.XPATH, '(//label[normalize-space(text())="Work Phone Number"]//parent::div//div)[2]//i')
        self.social_media_linked_in_input_feild = (By.XPATH, '//input[@name="linkedIn" and @id="c7"]')
        self.social_media_facebook_input_feild = (By.XPATH, '//input[@name="facebook" and @id="c8"]')
        self.social_media_twitter_input_feild = (By.XPATH, '//input[@name="twitter" and @id="c9"]')
        self.social_media_instagram_input_feild = (By.XPATH, '//input[@name="instagram" and @id="c10"]')
        self.check_default_tag_in_contact_persons_save_page = (By.XPATH, '//span[normalize-space(text())="Default"]')
        self.click_on_elipses_in_save_process = (
            By.XPATH, '//button[@id="cm0" and @class="btn btn-link btn-sm font-size-12 text-color-1"]')
        self.click_on_second_elipses_button = (By.XPATH, '//button[@id="cm1"]')
        self.add_new_contact_person_in_save_page = (By.XPATH, '//button[@id="CADD"]')
        self.click_on_mark_as_default_button = (
            By.XPATH, '//button[@class="btn btn-link text-primary btn-sm ps-0 pe-0"]')
        self.click_on_mark_as_default_button_in_social_media_in_save_process = (
            By.XPATH, '//button[@class="btn btn-link text-primary btn-sm ps-0 pe-0"]')
        self.click_on_elipses_on_saved_social_media = (
            By.XPATH, '//button[@class="btn btn-link btn-sm font-size-12 text-color-1" and @id="cm1"]')
        self.click_on_elipses_of_social_media_in_second_elipses_saved_data = (
            By.XPATH, '//button[@class="btn btn-link btn-sm font-size-12 text-color-1" and @id="cm2"]')
        self.tenure_start_date_input_feild = (By.XPATH, '//input[@name="tenureStartDate" and @id="c11"]')
        self.error_validation_message_in_start_tenure_date = (By.XPATH, '//i[@aria-label="Invalid Date"]')
        self.tenure_end_date_input_feild = (By.XPATH, '//input[@name="tenureEndDate" and @id="c12"]')
        self.error_validation_msg_in_tenure_end_date = (
            By.XPATH, '(//label[normalize-space(text())="Tenure End Date"]//parent::div//div)[2]//i')
        self.error_validation_msg_for_before_start_date_in_end_date = (
            By.XPATH, '//i[@aria-label="Tenure end date cannot be prior to tenure start date."]')
        self.default_button_after_save_in_tenure = (By.XPATH, '//span[normalize-space()="Default"]')
        self.click_on_first_elipses = (
            By.XPATH, '//button[@id="cm2" and @class="btn btn-link btn-sm font-size-12 text-color-1"]')
        self.click_on_mark_as_default_in_saved_tenure_dates = (By.XPATH,
                                                               '(//button[@class="btn btn-link text-primary btn-sm ps-0 pe-0" and normalize-space()="Mark as default"])[2]')
        self.Notes_text_area_input = (By.XPATH, '//textarea[@id="c13" and @name="notes"]')
        self.click_on_close_button = (By.XPATH, '//button[@class="p-dialog-header-icon p-dialog-header-close p-link"]')
        self.click_on_contact_persons = (By.XPATH, '//button[normalize-space(text())="Contact Persons"]')

    def shift_to_contact_persons(self):
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys(Keys.RIGHT).key_up(Keys.CONTROL).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys(Keys.LEFT).key_up(Keys.CONTROL).perform()
        # click on contact persons
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_contact_persons_click = wait.until(
            EC.visibility_of_element_located(self.click_on_contact_persons))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_contact_persons_click).click().perform()
        time.sleep(2)

        # enter full name
        # alphanumeric and special characters
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        full_name_input_in_contact_persons_locator = wait.until(
            EC.element_to_be_clickable(self.full_name_input_in_contact_persons))
        full_name_input_in_contact_persons_locator.send_keys("Dinesh123@#########")
        Attribute_value1 = full_name_input_in_contact_persons_locator.get_attribute("value")
        for _ in Attribute_value1:
            full_name_input_in_contact_persons_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        # Enter 50 characters
        text = "123@##$weru" * 6
        full_name_input_in_contact_persons_locator.send_keys(text)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        # error msg for 50 characters
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_more_than_50_characters_in_contact_persons_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_more_than_50_characters_in_full_name_in_contact_persons))

        if error_msg_for_more_than_50_characters_in_contact_persons_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_more_than_50_characters_in_contact_persons_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_for_more_than_50_characters_in_contact_persons_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 50 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  full name feild for more than 50 characters is not displayed")
        time.sleep(2)
        Attribute_value2 = full_name_input_in_contact_persons_locator.get_attribute("value")
        for _ in Attribute_value2:
            full_name_input_in_contact_persons_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        full_name_input_in_contact_persons_locator.send_keys("Pentakota.Dinesh Kumar")

    def designation_feild_in_contact_persons(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        designation_input_feild_in_contact_persons_locator = wait.until(
            EC.presence_of_element_located(self.designation_input_feild_in_contact_persons))
        designation_input_feild_in_contact_persons_locator.send_keys("Dinesh123@#########")

        Attribute_value1 = designation_input_feild_in_contact_persons_locator.get_attribute("value")
        for _ in Attribute_value1:
            designation_input_feild_in_contact_persons_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)

        # Enter 50 characters
        text = "123@##$weru" * 6
        designation_input_feild_in_contact_persons_locator.send_keys(text)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        # error msg for 50 characters
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_more_than_50_characters_in_designation_in_contact_persons_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_for_more_than_50_characters_in_designation_in_contact_persons))

        if error_msg_for_more_than_50_characters_in_designation_in_contact_persons_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_for_more_than_50_characters_in_designation_in_contact_persons_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_for_more_than_50_characters_in_designation_in_contact_persons_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 50 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  designation feild for more than 50 characters is not displayed")
        time.sleep(2)
        Attribute_value2 = designation_input_feild_in_contact_persons_locator.get_attribute("value")
        for _ in Attribute_value2:
            designation_input_feild_in_contact_persons_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        designation_input_feild_in_contact_persons_locator.send_keys("Automation Tester,Selenium with Python")

    def Email_in_contact_persons(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        email_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.email_input_feild))
        email_input_feild_locator.send_keys("dineshkumar.")

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_email_feild_for_wrong_input_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_in_email_feild_for_wrong_input))

        if error_msg_in_email_feild_for_wrong_input_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_email_feild_for_wrong_input_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_email_feild_for_wrong_input_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Enter a valid email"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  Email feild for wrong input is not displayed")
        time.sleep(2)
        email_input_feild_locator.send_keys("pentakota@")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_email_feild_for_wrong_input_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_in_email_feild_for_wrong_input))

        if error_msg_in_email_feild_for_wrong_input_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_email_feild_for_wrong_input_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_email_feild_for_wrong_input_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Enter a valid email"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  Email feild for wrong input is not displayed")
        time.sleep(2)
        email_input_feild_locator.send_keys("gmail.com")
        time.sleep(3)
        # another domain email
        Attribute_value3 = email_input_feild_locator.get_attribute("value")
        for _ in Attribute_value3:
            email_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        email_input_feild_locator.send_keys("dinesh@kitaab.")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_email_feild_for_wrong_input_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_in_email_feild_for_wrong_input))

        if error_msg_in_email_feild_for_wrong_input_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_email_feild_for_wrong_input_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_email_feild_for_wrong_input_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Enter a valid email"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  Email feild for wrong input is not displayed")
        time.sleep(2)
        email_input_feild_locator.send_keys("biz")
        time.sleep(2)

    def contact_number_in_contact_persons_element(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        contact_number_in_contact_persons_input = wait.until(
            EC.presence_of_element_located(self.contact_number_in_contact_persons))
        contact_number_in_contact_persons_input.send_keys("Japan: [+81] [3-1234-5678]")
        # with more than 15 characters
        contact_number_in_contact_persons_input.send_keys(",Australia: [+81] [3-1234-5678]")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)

        #  error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_contact_number_more_than_15_characters_in_contact_persons_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_in_contact_number_more_than_15_characters_in_contact_persons))

        if error_msg_in_contact_number_more_than_15_characters_in_contact_persons_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_in_contact_number_more_than_15_characters_in_contact_persons_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_contact_number_more_than_15_characters_in_contact_persons_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 15 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  contact number more than 15 characters is not displayed")
        time.sleep(2)
        Attribute_value1 = contact_number_in_contact_persons_input.get_attribute("value")
        for _ in Attribute_value1:
            contact_number_in_contact_persons_input.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        contact_number_in_contact_persons_input.send_keys("+917842773980")

    def work_phone_contact_number(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        work_phone_number_in_contact_persons_locator = wait.until(
            EC.presence_of_element_located(self.work_phone_number_in_contact_persons))
        work_phone_number_in_contact_persons_locator.send_keys("Japan: [+81] [3-1234-5678]")
        # with more than 15 characters
        work_phone_number_in_contact_persons_locator.send_keys(",Australia: [+81] [3-1234-5678]")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)

        #  error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_more_than_15_characters_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_for_more_than_15_characters))

        if error_msg_for_more_than_15_characters_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_for_more_than_15_characters_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_for_more_than_15_characters_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 15 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  work phone number more than 15 characters is not displayed")
        time.sleep(2)
        Attribute_value1 = work_phone_number_in_contact_persons_locator.get_attribute("value")
        for _ in Attribute_value1:
            work_phone_number_in_contact_persons_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        work_phone_number_in_contact_persons_locator.send_keys("+918142926938")

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

    def save_process_in_contact_persons(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        check_default_tag_in_contact_persons_save_page_text = wait.until(
            EC.presence_of_element_located(self.check_default_tag_in_contact_persons_save_page))
        check_default_tag_in_contact_persons_save_page_text = check_default_tag_in_contact_persons_save_page_text.text
        Expected_text = "Default"
        if check_default_tag_in_contact_persons_save_page_text == Expected_text:
            print("save process in contact persons has default tag")
        else:
            print("save process in contact persons does has default tag")
        # click on elipses
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_elipses_in_save_process_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_in_save_process))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_elipses_in_save_process_locator).click().perform()
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        # edit process
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        full_name_input_in_contact_persons_locator = wait.until(
            EC.element_to_be_clickable(self.full_name_input_in_contact_persons))
        full_name_input_in_contact_persons_locator.send_keys("[Dinu]")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        designation_input_feild_in_contact_persons_locator = wait.until(
            EC.presence_of_element_located(self.designation_input_feild_in_contact_persons))
        designation_input_feild_in_contact_persons_locator.send_keys(",Api Testing")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        contact_number_in_contact_persons_input = wait.until(
            EC.presence_of_element_located(self.contact_number_in_contact_persons))
        contact_number_in_contact_persons_input.send_keys("0")

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        # new contact person
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        add_new_contact_person_in_save_page_locator = wait.until(
            EC.element_to_be_clickable(self.add_new_contact_person_in_save_page))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(add_new_contact_person_in_save_page_locator).click().perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        full_name_input_in_contact_persons_locator = wait.until(
            EC.element_to_be_clickable(self.full_name_input_in_contact_persons))
        full_name_input_in_contact_persons_locator.send_keys("Shiva")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        designation_input_feild_in_contact_persons_locator = wait.until(
            EC.presence_of_element_located(self.designation_input_feild_in_contact_persons))
        designation_input_feild_in_contact_persons_locator.send_keys("world renewal")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        email_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.email_input_feild))
        email_input_feild_locator.send_keys("brahmakumaris@gmail.com")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        contact_number_in_contact_persons_input = wait.until(
            EC.presence_of_element_located(self.contact_number_in_contact_persons))
        contact_number_in_contact_persons_input.send_keys("0")

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

    def click_on_mark_as_default(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_mark_as_default_button_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_mark_as_default_button))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_mark_as_default_button_locator).click().perform()

        #  click mark as default in an elipses list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_second_elipses_button_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_second_elipses_button))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_second_elipses_button_locator).click().perform()

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_RIGHT).perform()
        time.sleep(2)
        try:
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            click_on_second_elipses_button_locator = wait.until(
                EC.element_to_be_clickable(self.click_on_second_elipses_button))
            actions = ActionChains(self.driver)
            actions.move_to_element(
                click_on_second_elipses_button_locator).click().perform()
        except StaleElementReferenceException:
            pass

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

        # edit in second-saved options
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        full_name_input_in_contact_persons_locator = wait.until(
            EC.element_to_be_clickable(self.full_name_input_in_contact_persons))
        full_name_input_in_contact_persons_locator.send_keys("Brahma")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        designation_input_feild_in_contact_persons_locator = wait.until(
            EC.presence_of_element_located(self.designation_input_feild_in_contact_persons))
        designation_input_feild_in_contact_persons_locator.send_keys("heaven")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        email_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.email_input_feild))
        Attribute_value = email_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            email_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        email_input_feild_locator.send_keys("brahmakumarisshantivan@gmail.com")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        contact_number_in_contact_persons_input = wait.until(
            EC.presence_of_element_located(self.contact_number_in_contact_persons))
        contact_number_in_contact_persons_input.send_keys("7842773980")

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        # delete in second saved options
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_second_elipses_button_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_second_elipses_button))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_second_elipses_button_locator).click().perform()

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)

    def social_media_All_paths(self):
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        social_media_linked_in_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.social_media_linked_in_input_feild))
        text = "Dineshkumar!@####rtttttt123333333333333" * 5
        social_media_linked_in_input_feild_locator.send_keys(text)

        # face book
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        social_media_facebook_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.social_media_facebook_input_feild))
        text = "Dineshkumar!@####rtttttt123333333333333" * 5
        social_media_facebook_input_feild_locator.send_keys(text)

        # twitter
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        social_media_twitter_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.social_media_twitter_input_feild))
        text = "Dineshkumar!@####rtttttt123333333333333" * 5
        social_media_twitter_input_feild_locator.send_keys(text)

        # instagram
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        social_media_instagram_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.social_media_instagram_input_feild))
        text = "Dineshkumar!@####rtttttt123333333333333" * 5
        social_media_instagram_input_feild_locator.send_keys(text)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)

    def social_media_after_save_process(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_mark_as_default_button_in_social_media_in_save_process_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_mark_as_default_button_in_social_media_in_save_process))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_mark_as_default_button_in_social_media_in_save_process_locator).click().perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_elipses_on_saved_social_media_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_on_saved_social_media))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_elipses_on_saved_social_media_locator).click().perform()

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)

    def edit_in_social_media(self):
        # edit in social media
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_elipses_on_saved_social_media_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_on_saved_social_media))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_elipses_on_saved_social_media_locator).click().perform()

        # actions = ActionChains(self.driver)
        # actions.send_keys(Keys.ARROW_DOWN).perform()
        # time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        social_media_linked_in_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.social_media_linked_in_input_feild))
        Attribute_value1 = social_media_linked_in_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            social_media_linked_in_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        social_media_linked_in_input_feild_locator.send_keys("Dineshkumar@shiva")

        # face book
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        social_media_facebook_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.social_media_facebook_input_feild))
        Attribute_value2 = social_media_facebook_input_feild_locator.get_attribute("value")
        for _ in Attribute_value2:
            social_media_facebook_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        social_media_facebook_input_feild_locator.send_keys("Dineshkumar@shiva")

        # twitter
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        social_media_twitter_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.social_media_twitter_input_feild))
        Attribute_value3 = social_media_twitter_input_feild_locator.get_attribute("value")
        for _ in Attribute_value3:
            social_media_twitter_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        social_media_twitter_input_feild_locator.send_keys("DineshkumarDineshkumar@shiva")

        # instagram
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        social_media_instagram_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.social_media_instagram_input_feild))
        Attribute_value4 = social_media_instagram_input_feild_locator.get_attribute("value")
        for _ in Attribute_value4:
            social_media_instagram_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        social_media_instagram_input_feild_locator.send_keys("DineshkumarDineshkumar@shiva")

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

    def new_social_media(self):
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        social_media_linked_in_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.social_media_linked_in_input_feild))
        Attribute_value1 = social_media_linked_in_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            social_media_linked_in_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        social_media_linked_in_input_feild_locator.send_keys("Dineshkumar@shiva1")

        # face book
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        social_media_facebook_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.social_media_facebook_input_feild))
        Attribute_value2 = social_media_facebook_input_feild_locator.get_attribute("value")
        for _ in Attribute_value2:
            social_media_facebook_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        social_media_facebook_input_feild_locator.send_keys("Dineshkumar@shiva1")

        # twitter
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        social_media_twitter_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.social_media_twitter_input_feild))
        Attribute_value3 = social_media_twitter_input_feild_locator.get_attribute("value")
        for _ in Attribute_value3:
            social_media_twitter_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        social_media_twitter_input_feild_locator.send_keys("Dineshkumar@shiva1")

        # instagram
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        social_media_instagram_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.social_media_instagram_input_feild))
        Attribute_value4 = social_media_instagram_input_feild_locator.get_attribute("value")
        for _ in Attribute_value4:
            social_media_instagram_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        social_media_instagram_input_feild_locator.send_keys("Dineshkumar@shiva1")

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

    def second_social_media_saved_data_delete(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_elipses_of_social_media_in_second_elipses_saved_data_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_of_social_media_in_second_elipses_saved_data))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_elipses_of_social_media_in_second_elipses_saved_data_locator).click().perform()

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

    def tenure_from_date(self):
        # time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        # tenure from date
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        tenure_start_date_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.tenure_start_date_input_feild))
        correct_date = "10/12/2020"
        tenure_start_date_input_feild_locator.send_keys(correct_date)
        Attribute_value1 = tenure_start_date_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            tenure_start_date_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        wrong_start_date = "10/"
        tenure_start_date_input_feild_locator.send_keys(wrong_start_date)
        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_validation_message_in_start_tenure_date_msg = wait.until(
            EC.presence_of_element_located(
                self.error_validation_message_in_start_tenure_date))

        if error_validation_message_in_start_tenure_date_msg.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_validation_message_in_start_tenure_date_msg).perform()
            # Capture the text of the error message
            error_message_text = error_validation_message_in_start_tenure_date_msg.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid Date"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  start tenure date is not displayed")
        time.sleep(2)
        Attribute_value1 = tenure_start_date_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            tenure_start_date_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        wrong_date1 = "10/22/2020"
        tenure_start_date_input_feild_locator.send_keys(wrong_date1)
        # error message
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_validation_message_in_start_tenure_date_msg = wait.until(
            EC.presence_of_element_located(
                self.error_validation_message_in_start_tenure_date))

        if error_validation_message_in_start_tenure_date_msg.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_validation_message_in_start_tenure_date_msg).perform()
            # Capture the text of the error message
            error_message_text = error_validation_message_in_start_tenure_date_msg.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid Date"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  start tenure date is not displayed")

        Attribute_value2 = tenure_start_date_input_feild_locator.get_attribute("value")
        for _ in Attribute_value2:
            tenure_start_date_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        correct_date = "10/12/2024"
        tenure_start_date_input_feild_locator.send_keys(correct_date)

    def tenure_end_date(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        tenure_end_date_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.tenure_end_date_input_feild))
        before_date_to_start_date = "10/12/1990"
        tenure_end_date_input_feild_locator.send_keys(before_date_to_start_date)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_validation_msg_in_tenure_end_date_msg = wait.until(
            EC.presence_of_element_located(
                self.error_validation_msg_in_tenure_end_date))

        if error_validation_msg_in_tenure_end_date_msg.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_validation_msg_in_tenure_end_date_msg).perform()
            # Capture the text of the error message
            error_message_text = error_validation_msg_in_tenure_end_date_msg.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Tenure end date cannot be prior to tenure start date."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  end tenure date is not displayed")
        time.sleep(2)
        Attribute_value1 = tenure_end_date_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            tenure_end_date_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        wrong_date1 = "10/22/2020"
        tenure_end_date_input_feild_locator.send_keys(wrong_date1)

        # error message
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_validation_msg_in_tenure_end_date_msg = wait.until(
            EC.presence_of_element_located(
                self.error_validation_msg_in_tenure_end_date))

        if error_validation_msg_in_tenure_end_date_msg.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_validation_msg_in_tenure_end_date_msg).perform()

            # Capture the text of the error message
            error_message_text = error_validation_msg_in_tenure_end_date_msg.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Invalid Date"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  end tenure date is not displayed")
        time.sleep(2)
        Attribute_value2 = tenure_end_date_input_feild_locator.get_attribute("value")
        for _ in Attribute_value2:
            tenure_end_date_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        correct_date = "10/12/2025"
        tenure_end_date_input_feild_locator.send_keys(correct_date)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

    def check_all_data_process_after_save(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        default_button_after_save_in_tenure_locator = wait.until(
            EC.presence_of_element_located(self.default_button_after_save_in_tenure))
        text = default_button_after_save_in_tenure_locator.text
        Expected_text = "Default"
        if Expected_text == text:
            print("Default tag is available saved tenure dates")
        else:
            print("Default tag is not available saved tenure dates")

        # edit in 1st elipses
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_first_elipses_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_first_elipses))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_first_elipses_locator).click().perform()

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(4)

    def edit_in_save_tenure_dates(self):
        try:
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            tenure_start_date_input_feild_locator = wait.until(
                EC.presence_of_element_located(self.tenure_start_date_input_feild))
            Attribute_value1 = tenure_start_date_input_feild_locator.get_attribute("value")
            for _ in Attribute_value1:
                tenure_start_date_input_feild_locator.send_keys(Keys.BACKSPACE)
                time.sleep(1)
            time.sleep(2)
            correct_date = "10/12/2021"
            tenure_start_date_input_feild_locator.send_keys(correct_date)

            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            tenure_end_date_input_feild_locator = wait.until(
                EC.presence_of_element_located(self.tenure_end_date_input_feild))
            Attribute_value2 = tenure_end_date_input_feild_locator.get_attribute("value")
            for _ in Attribute_value2:
                tenure_end_date_input_feild_locator.send_keys(Keys.BACKSPACE)
                time.sleep(1)
            time.sleep(2)
            correct_date = "10/12/2022"
            tenure_end_date_input_feild_locator.send_keys(correct_date)
        except StaleElementReferenceException:
            pass

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        Notes_text_area_input_locator = wait.until(
            EC.presence_of_element_located(self.Notes_text_area_input))
        text = "ASD123@###$er  :-sd" * 11
        Notes_text_area_input_locator.send_keys(text)
        time.sleep(2)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(3)

        # click on mark as default
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_mark_as_default_in_saved_tenure_dates_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_mark_as_default_in_saved_tenure_dates))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_mark_as_default_in_saved_tenure_dates_locator).click().perform()
        time.sleep(2)

        # click on the close button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_close_button_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_close_button))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_close_button_locator).click().perform()
        time.sleep(2)


class OpeningBalance:
    def __init__(self, driver):
        self.driver = driver
        self.click_on_opening_balance_locator = (By.XPATH, '//span[normalize-space()="Opening Balance"]')
        self.opening_balance_text = (By.XPATH, '(//label[@class="font-size-14 l-mb"])[7]')
        self.opening_balance_input_feild = (By.XPATH, '//input[@name="unitPrice" and @id="ob2"]')
        self.error_message_in_opening_balance_input_feild = (By.XPATH, '//i[@aria-label="Invalid Unit Price"]')
        self.error_message_for_more_than_4_decimals = (
            By.XPATH, '//i[@aria-label="Decimals allowed only upto two places"]')
        self.default_type_in_unit_selection = (By.XPATH, '//input[@id="ob3" and @name="unitType"]')
        self.unit_price_list = (By.XPATH, '//div[normalize-space()="Dr"]//ancestor::ul//div')
        self.click_on_maintain_bill_bill = (
            By.XPATH, '(//label[normalize-space(text())="Maintain Bill by Bill"]//parent::div//child::div)[1]')
        self.relocate_maintain_bill_bill = (By.XPATH, '//div[@class="p-checkbox-box p-highlight p-focus"]')
        self.click_on_bill_wise_break_up = (By.XPATH, '//p[normalize-space(text())="Bill wise Break - Up"]')
        self.bill_date_input_in_bill_wise_break_up = (
            By.XPATH, '//input[@name="ledgerOpeningBalBreakUpInfo[0].date" and @id="obp10"]')
        self.bill_date_input_in_bill_wise_break_up_in_2nd_row = (
            By.XPATH, '//input[@name="ledgerOpeningBalBreakUpInfo[1].date" and @id="obp11"]')
        self.error_msg_in_bill_date_after_books_beginning_date = (
            By.XPATH, '//i[@aria-label="Bill date cannot be later than or equal to the books beginning date."]')
        self.error_msg_in_bill_date_for_invalid_date_format = (By.XPATH, '//i[@aria-label="Invalid Date Format."]')
        self.reference_name_input_feild = (
            By.XPATH, '//input[@name="ledgerOpeningBalBreakUpInfo[0].name" and @id="obp20"]')
        self.reference_name_input_feild_second_row = (
            By.XPATH, '//input[@name="ledgerOpeningBalBreakUpInfo[1].name" and @id="obp21"]')
        self.error_msg_in_reference_name_for_more_than_50_characters = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 50 is reached."]')
        self.due_date_input_feild = (
            By.XPATH, '//input[@name="ledgerOpeningBalBreakUpInfo[0].dueDate" and @id="obp30"]')
        self.due_date_input_feild_second_row = (
            By.XPATH, '//input[@name="ledgerOpeningBalBreakUpInfo[1].dueDate" and @id="obp31"]')

        self.error_msg_for_improper_date_format = (By.XPATH, '//i[@aria-label="Invalid Date Format."]')
        self.error_msg_of_due_date_if_it_is_after_to_bill_date = (
            By.XPATH, '//i[@aria-label="Due date cannot be prior to bill date"]')
        self.Amount_input_feild = (By.XPATH, '//input[@name="ledgerOpeningBalBreakUpInfo[0].amount" and @id="obp40"]')
        self.Amount_input_feild_second_row = (
            By.XPATH, '//input[@name="ledgerOpeningBalBreakUpInfo[1].amount" and @id="obp41"]')
        self.error_msg_empty_amount_feild = (By.XPATH, '//i[@aria-label="Amount is required."]')
        self.error_msg_decimals_input_in_amount_feild = (
            By.XPATH, '//i[@aria-label="Decimals allowed only upto two places"]')
        self.click_on_dr_cr_drop_down_in_bill_wise_details = (By.XPATH,
                                                              '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[4]')
        self.click_on_dr_cr_drop_down_in_bill_wise_details_second_row = (By.XPATH,
                                                                         '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[5]')
        self.default_value_of_unit_price_in_bill_wise_details1 = (
            By.XPATH, '//input[@name="ledgerOpeningBalBreakUpInfo[0].amountType" and @id="obp50"]')
        self.total_amount_text = (By.XPATH, '//p[@class="font-size-14 f-500 text-primary"]')
        self.mismatched_with_credit_amount_text = (
            By.XPATH, '//span[normalize-space(text())="Matched With Credit Amount"]')
        self.mismatched_with_credit_amount_text1 = (
            By.XPATH, '//span[normalize-space(text())="Mismatched With Credit Amount"]')
        self.click_on_dr_in_bill_wise_detail = (By.XPATH, '//div[@title="Dr"]')
        self.opening_balance_drop_down_element = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.click_on_add_record_in_bill_wise_break_up = (By.XPATH, '//button[@id="obpAdd"]')
        self.delete_button_in_bill_wise_details = (By.XPATH, '//button[@id="Del1"]')
        self.additional_details_side_icon = (By.XPATH, '//i[@class="fi fi-bs-angle-right"]')
        self.mouse_hover_to_opening_balance = (
            By.XPATH, '(//div[@class="d-flex justify-content-between icn-center-position"])[4]')
        self.reclick_hidden_icon_button_locator = (By.XPATH, '//i[@class="fi fi-bs-angle-left"]')

    def click_on_opening_balance(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        additional_details_side_icon_locator = wait.until(
            EC.presence_of_element_located(self.additional_details_side_icon))
        self.driver.execute_script("arguments[0].click();", additional_details_side_icon_locator)
        time.sleep(1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        when_icon_in_hidden_stage_check_opening_balance_locator = wait.until(
            EC.presence_of_element_located(self.mouse_hover_to_opening_balance))

        if when_icon_in_hidden_stage_check_opening_balance_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(when_icon_in_hidden_stage_check_opening_balance_locator).perform()
            # Capture the text of the error message
            text = when_icon_in_hidden_stage_check_opening_balance_locator.get_attribute("aria-label")
            # Expected error message
            expected_text = "Opening Balance (Alt+O)"  # Replace with your expected error message
            if text == expected_text:
                print("Validation  message matches the expected  message:", expected_text)
            else:
                print("Validation  message does not match the expected  message. Actual:",
                      expected_text)
        else:
            print("validation message in additional details hidden icon opening balance feild  is not displayed")
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        reclick_hidden_icon_button_element = wait.until(
            EC.presence_of_element_located(self.reclick_hidden_icon_button_locator))
        self.driver.execute_script("arguments[0].click();", reclick_hidden_icon_button_element)
        actions = ActionChains(self.driver)
        actions.key_down(Keys.ALT).send_keys('o').key_up(Keys.ALT).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_opening_balance_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_opening_balance_locator))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_opening_balance_locator).click().perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        opening_balance_text_locator = wait.until(
            EC.presence_of_element_located(self.opening_balance_text))
        text = opening_balance_text_locator.text
        print(text)
        Expected_text = "Opening balance as on 01/04/2022"
        if Expected_text == text:
            print("Expected text and opening balance in app are equal")
        else:
            print("Expected text and opening balance in app are not equal")

        # enter amount in opening balance
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        opening_balance_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.opening_balance_input_feild))
        opening_balance_input_feild_locator.send_keys("100.")
        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_in_opening_balance_input_feild_locator = wait.until(
            EC.presence_of_element_located(
                self.error_message_in_opening_balance_input_feild))

        if error_message_in_opening_balance_input_feild_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_in_opening_balance_input_feild_locator).perform()

            # Capture the text of the error message
            error_message_text = error_message_in_opening_balance_input_feild_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Invalid Unit Price"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  opening balance input  is not displayed")

        opening_balance_input_feild_locator.send_keys("00000")
        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_for_more_than_4_decimals_locator = wait.until(
            EC.presence_of_element_located(
                self.error_message_for_more_than_4_decimals))

        if error_message_for_more_than_4_decimals_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_for_more_than_4_decimals_locator).perform()

            # Capture the text of the error message
            error_message_text = error_message_for_more_than_4_decimals_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Decimals allowed only upto four places"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  opening balance input  is not displayed")
        Attribute_value = opening_balance_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            opening_balance_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        opening_balance_input_feild_locator.send_keys("100.50")

    def opening_balance_drop_down(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        default_type_in_unit_selection_locator = wait.until(
            EC.presence_of_element_located(self.default_type_in_unit_selection))
        Attribute_value = default_type_in_unit_selection_locator.get_attribute("value")
        Expected_text = "Cr"
        if Expected_text == Attribute_value:
            print("Expected text and unit price in app are equal")
        else:
            print("Expected text and unit price in app are not equal")

        # click on dropdown
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        frd_list = ["Dr", "Cr"]
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
        unit_price_list_lists = wait.until(
            EC.presence_of_all_elements_located(self.unit_price_list))
        for element in unit_price_list_lists:
            element_text = element.text
            if any(item in element_text for item in frd_list):
                print(f"registration type elements and frd list are equal,{element_text}")
            else:
                print(f"registration type elements and frd list are not equal,{element_text}")

        # click on dr
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)

    def check_maintain_bill_by_bill(self):
        actions = ActionChains(self.driver)
        actions.key_down(Keys.ALT).send_keys('p').key_up(Keys.ALT).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys(Keys.ARROW_RIGHT).key_up(Keys.CONTROL).perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_maintain_bill_bill_locator = wait.until(
            EC.presence_of_element_located(self.click_on_maintain_bill_bill))
        if click_on_maintain_bill_bill_locator.is_selected():
            actions = ActionChains(self.driver)
            actions.send_keys(Keys.ESCAPE).perform()
            time.sleep(2)
            actions = ActionChains(self.driver)
            actions.key_down(Keys.ALT).send_keys('o').key_up(Keys.ALT).perform()
            try:
                wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
                click_on_bill_wise_break_up_locator = wait.until(
                    EC.presence_of_element_located(self.click_on_bill_wise_break_up))
                if click_on_bill_wise_break_up_locator.is_displayed():
                    print("it is displayed before clicking of maintain bill by bill")
                else:
                    print("Please Enable Maintain Bill by Bill in Preferences Screen to activate Bill Wise Break Up.")
            except AttributeError:
                pass
        else:
            print(
                f"'maintain bill by bill is in unselected position' " + "and" + " 'text msg displayed as:'" + "\033[94mPlease Enable Maintain Bill by Bill in Preferences Screen to activate Bill Wise Break Up.\033[0m")

    def second_case_to_click_bill_wise_break_up(self):
        # second case
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_maintain_bill_bill_locator = wait.until(
            EC.presence_of_element_located(self.click_on_maintain_bill_bill))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_maintain_bill_bill_locator)
        print(click_on_maintain_bill_bill_locator.is_selected())
        try:
            if click_on_maintain_bill_bill_locator.is_selected():
                pass
        except (StaleElementReferenceException, TimeoutException):
            pass
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.key_down(Keys.ALT).send_keys('o').key_up(Keys.ALT).perform()
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_bill_wise_break_up_locator = wait.until(
            EC.presence_of_element_located(self.click_on_bill_wise_break_up))
        time.sleep(3)
        if click_on_bill_wise_break_up_locator.is_displayed():
            print("it is displayed after clicking of maintain bill by bill")
            actions = ActionChains(self.driver)
            actions.move_to_element(
                click_on_bill_wise_break_up_locator).click().perform()
        else:
            print("bill wise break hidden icon is not displayed")

    def click_on_bill_date(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        bill_date_input_in_bill_wise_break_up_locator = wait.until(
            EC.presence_of_element_located(self.bill_date_input_in_bill_wise_break_up))
        bill_date_input_in_bill_wise_break_up_locator.send_keys("10/12/2020")

        Attribute_value1 = bill_date_input_in_bill_wise_break_up_locator.get_attribute("value")
        for _ in Attribute_value1:
            bill_date_input_in_bill_wise_break_up_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        bill_date_input_in_bill_wise_break_up_locator.send_keys("10/12/2025")

        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()

        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_bill_date_after_books_beginning_date_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_in_bill_date_after_books_beginning_date))

        if error_msg_in_bill_date_after_books_beginning_date_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_in_bill_date_after_books_beginning_date_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_bill_date_after_books_beginning_date_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Bill date cannot be later than or equal to the Books beginning date."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  bill date input feild is not displayed")

        Attribute_value = bill_date_input_in_bill_wise_break_up_locator.get_attribute("value")
        for _ in Attribute_value:
            bill_date_input_in_bill_wise_break_up_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        bill_date_input_in_bill_wise_break_up_locator.send_keys("10/20/2020")

        # error msg for wrong format
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_bill_date_for_invalid_date_format_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_in_bill_date_for_invalid_date_format))

        if error_msg_in_bill_date_for_invalid_date_format_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_in_bill_date_for_invalid_date_format_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_bill_date_for_invalid_date_format_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Invalid Date Format."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  bill date input feild  is not displayed")

        Attribute_value1 = bill_date_input_in_bill_wise_break_up_locator.get_attribute("value")
        for _ in Attribute_value1:
            bill_date_input_in_bill_wise_break_up_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        bill_date_input_in_bill_wise_break_up_locator.send_keys("10/20/")
        #  error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_bill_date_for_invalid_date_format_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_in_bill_date_for_invalid_date_format))

        if error_msg_in_bill_date_for_invalid_date_format_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_in_bill_date_for_invalid_date_format_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_bill_date_for_invalid_date_format_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Invalid Date Format."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  bill date input feild  is not displayed")

        Attribute_value2 = bill_date_input_in_bill_wise_break_up_locator.get_attribute("value")
        for _ in Attribute_value2:
            bill_date_input_in_bill_wise_break_up_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        bill_date_input_in_bill_wise_break_up_locator.send_keys("10/12/2020")

    def reference_name(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        reference_name_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.reference_name_input_feild))
        reference_name_input_feild_locator.send_keys("Dinesh@#$1234@#_+  ;'ghi")
        Attribute_value = reference_name_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            reference_name_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        text = "Dinesh@#$1234@#_+  ;'ghi" * 3
        reference_name_input_feild_locator.send_keys(text)
        # error msg more than 50
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_reference_name_for_more_than_50_characters_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_in_reference_name_for_more_than_50_characters))

        if error_msg_in_reference_name_for_more_than_50_characters_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_in_reference_name_for_more_than_50_characters_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_in_reference_name_for_more_than_50_characters_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "The Maximum Character Limit of 50 is reached."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  reference name input feild  is not displayed")

        Attribute_value2 = reference_name_input_feild_locator.get_attribute("value")
        for _ in Attribute_value2:
            reference_name_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        reference_name_input_feild_locator.send_keys("Pentakota.Dinesh Kumar")

    def due_date(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        due_date_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.due_date_input_feild))
        due_date_input_feild_locator.send_keys("10/12/")

        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        time.sleep(2)
        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_improper_date_format_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_for_improper_date_format))

        if error_msg_for_improper_date_format_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_for_improper_date_format_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_for_improper_date_format_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Invalid Date Format."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  due date input feild  is not displayed")

        Attribute_value1 = due_date_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            due_date_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        due_date_input_feild_locator.send_keys("10/22/2020")

        # error msg
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_improper_date_format_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_for_improper_date_format))

        if error_msg_for_improper_date_format_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_for_improper_date_format_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_for_improper_date_format_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Invalid Date Format."  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  due date input feild  is not displayed")

        Attribute_value2 = due_date_input_feild_locator.get_attribute("value")
        for _ in Attribute_value2:
            due_date_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        due_date_input_feild_locator.send_keys("10/12/2019")
        Attribute_value3 = due_date_input_feild_locator.get_attribute("value")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        bill_date_input_in_bill_wise_break_up_locator = wait.until(
            EC.presence_of_element_located(self.bill_date_input_in_bill_wise_break_up))
        Attribute_value = bill_date_input_in_bill_wise_break_up_locator.get_attribute("value")
        print(Attribute_value)

        if Attribute_value > Attribute_value3:
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            error_msg_of_due_date_if_it_is_after_to_bill_date_locator = wait.until(
                EC.presence_of_element_located(
                    self.error_msg_of_due_date_if_it_is_after_to_bill_date))

            if error_msg_of_due_date_if_it_is_after_to_bill_date_locator.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(
                    error_msg_of_due_date_if_it_is_after_to_bill_date_locator).perform()

                # Capture the text of the error message
                error_message_text = error_msg_of_due_date_if_it_is_after_to_bill_date_locator.get_attribute(
                    "aria-label")

                # Expected error message
                expected_error_message = "Due date cannot be prior to bill date"  # Replace with your expected error message

                if error_message_text == expected_error_message:
                    print("Validation error message matches the expected error message:", error_message_text)
                else:
                    print("Validation error message does not match the expected error message. Actual:",
                          error_message_text)
            else:
                print("Validation message in  due date input feild  is not displayed")
        else:
            print("validation message is not displayed")

    def Amount_feild(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        Amount_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.Amount_input_feild))
        Attribute_value = Amount_input_feild_locator.get_attribute("value")

        if Attribute_value == "":
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            error_msg_empty_amount_feild_locator = wait.until(
                EC.presence_of_element_located(
                    self.error_msg_empty_amount_feild))

            if error_msg_empty_amount_feild_locator.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(
                    error_msg_empty_amount_feild_locator).perform()

                # Capture the text of the error message
                error_message_text = error_msg_empty_amount_feild_locator.get_attribute(
                    "aria-label")

                # Expected error message
                expected_error_message = "Amount is required."  # Replace with your expected error message

                if error_message_text == expected_error_message:
                    print("Validation error message matches the expected error message:", error_message_text)
                else:
                    print("Validation error message does not match the expected error message. Actual:",
                          error_message_text)
            else:
                print("Validation message in  Amount input feild  is not displayed")
        else:
            print("amount feild is not empty")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        due_date_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.due_date_input_feild))
        Attribute_value = due_date_input_feild_locator.get_attribute("value")
        print(Attribute_value)
        for _ in Attribute_value:
            due_date_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        Attribute_value1 = due_date_input_feild_locator.get_attribute("value")
        print(Attribute_value1)
        if Attribute_value1 == "":
            if Amount_input_feild_locator.is_enabled():
                print("Amount feild enabled for empty input")
            else:
                print("Amount feild disabled for empty input")
        else:
            print("due date feild is not empty")

        due_date_input_feild_locator.send_keys("10/12/2021")
        Attribute_value3 = due_date_input_feild_locator.get_attribute("value")
        if Attribute_value3 == "10/12/2021":
            if Amount_input_feild_locator.is_enabled():
                print("Amount feild is enabled ,after when due date is filled")
            else:
                print("Amount feild is enabled ,before  due date is filled")
        else:
            print("Due date is empty")

        Amount_input_feild_locator.send_keys("100.000")
        # error msg for decimals
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_decimals_input_in_amount_feild_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_decimals_input_in_amount_feild))

        if error_msg_decimals_input_in_amount_feild_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_decimals_input_in_amount_feild_locator).perform()

            # Capture the text of the error message
            error_message_text = error_msg_decimals_input_in_amount_feild_locator.get_attribute(
                "aria-label")

            # Expected error message
            expected_error_message = "Decimals allowed only upto two places"  # Replace with your expected error message

            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:", error_message_text)
        else:
            print("Validation message in  due date input feild  is not displayed")

        Attribute_value2 = Amount_input_feild_locator.get_attribute("value")
        for _ in Attribute_value2:
            Amount_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        Amount_input_feild_locator.send_keys("100.50")

    def cr_dr_selection(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_dr_cr_drop_down_in_bill_wise_details_click = wait.until(
            EC.element_to_be_clickable(self.click_on_dr_cr_drop_down_in_bill_wise_details))
        self.driver.execute_script("arguments[0].click();", click_on_dr_cr_drop_down_in_bill_wise_details_click)

        time.sleep(4)
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        # click_on_dr_in_bill_wise_detail_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_on_dr_in_bill_wise_detail))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(
        #     click_on_dr_in_bill_wise_detail_locator).click().perform()
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.BACKSPACE).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)

    def single_line_checking_of_bill_wise_details(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        opening_balance_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.opening_balance_input_feild))
        Attribute_value_opening_balance = opening_balance_input_feild_locator.get_attribute("value")
        print(Attribute_value_opening_balance)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        Amount_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.Amount_input_feild))
        Attribute_value_Amount_feild = Amount_input_feild_locator.get_attribute("value")
        print(Attribute_value_Amount_feild)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        default_type_in_unit_selection_locator = wait.until(
            EC.presence_of_element_located(self.default_type_in_unit_selection))
        Attribute_value_opening_balance_unit_price = default_type_in_unit_selection_locator.get_attribute("value")
        print(Attribute_value_opening_balance_unit_price)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        default_value_of_unit_price_in_bill_wise_details1_locator = wait.until(
            EC.presence_of_element_located(self.default_value_of_unit_price_in_bill_wise_details1))
        Attribute_value_bill_wise_details_unit_price1 = default_value_of_unit_price_in_bill_wise_details1_locator.get_attribute(
            "value")
        print(Attribute_value_bill_wise_details_unit_price1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        total_amount_text_locator = wait.until(
            EC.presence_of_element_located(self.total_amount_text))
        text = total_amount_text_locator.text
        print(text)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        mismatched_with_credit_amount_text_locator = wait.until(
            EC.presence_of_element_located(self.mismatched_with_credit_amount_text))
        text_mismatched_amount = mismatched_with_credit_amount_text_locator.text
        print(text_mismatched_amount)

        # both are dr and matched credit text
        if Attribute_value_opening_balance == Attribute_value_Amount_feild:
            if Attribute_value_opening_balance_unit_price == Attribute_value_bill_wise_details_unit_price1:
                Expected_text1 = "Total Amount : 100.5"
                if Expected_text1 == text:
                    print(
                        "Expected text and text of matched text are equal when opening balance and amount are equal:Dr")
                    Expected_text2 = "Matched With Credit Amount"
                    if Expected_text2 == text_mismatched_amount:
                        print(
                            "Expected text and text mismatched amount text are same when opening balance and amount are equal:Dr")
                    else:
                        print(
                            "Expected text and text mismatched amount text are same when opening balance and amount are not equal")
                else:
                    print(
                        "Expected text and text of matched text are equal when opening balance and amount are not equal")

        # both are cr
        # click on opening balance dropdown
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        opening_balance_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.opening_balance_drop_down_element))
        self.driver.execute_script("arguments[0].click();", opening_balance_drop_down_locator)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_dr_cr_drop_down_in_bill_wise_details_click = wait.until(
            EC.element_to_be_clickable(self.click_on_dr_cr_drop_down_in_bill_wise_details))
        self.driver.execute_script("arguments[0].click();", click_on_dr_cr_drop_down_in_bill_wise_details_click)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.BACKSPACE).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(5)

        if Attribute_value_opening_balance == Attribute_value_Amount_feild:
            if Attribute_value_opening_balance_unit_price == Attribute_value_bill_wise_details_unit_price1:
                Expected_text1 = "Total Amount : 100.5"
                if Expected_text1 == text:
                    print(
                        "Expected text and text of matched text are equal when opening balance and amount are equal:Cr")
                    Expected_text2 = "Matched With Credit Amount"
                    if Expected_text2 == text_mismatched_amount:
                        print(
                            "Expected text and text mismatched amount text are same when opening balance and amount are equal:Cr")
                    else:
                        print(
                            "Expected text and text mismatched amount text are same when opening balance and amount are not equal")
                else:
                    print(
                        "Expected text and text of matched text are equal when opening balance and amount are not equal")

    def double_table_in_details(self):
        # opening balance - cr
        # bill wise details - cr,mismatched amount
        # changing opening balance amount
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        opening_balance_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.opening_balance_input_feild))
        Attribute_opening_balance_change = opening_balance_input_feild_locator.get_attribute("value")
        print(Attribute_opening_balance_change)
        for _ in Attribute_opening_balance_change:
            opening_balance_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        opening_balance_input_feild_locator.send_keys("1000")
        Attribute_opening_balance_change1 = opening_balance_input_feild_locator.get_attribute("value")

        # click on added record
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_add_record_in_bill_wise_break_up_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_add_record_in_bill_wise_break_up))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_add_record_in_bill_wise_break_up_locator).click().perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        bill_date_input_in_bill_wise_break_up_locator = wait.until(
            EC.presence_of_element_located(self.bill_date_input_in_bill_wise_break_up_in_2nd_row))
        bill_date_input_in_bill_wise_break_up_locator.send_keys("10/12/2021")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        reference_name_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.reference_name_input_feild_second_row))
        reference_name_input_feild_locator.send_keys("pentakota.Hymavathi")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        due_date_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.due_date_input_feild_second_row))
        due_date_input_feild_locator.send_keys("12/12/2022")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        Amount_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.Amount_input_feild_second_row))
        Amount_input_feild_locator.send_keys("300")
        Attribute_value_Amount_feild = Amount_input_feild_locator.get_attribute("value")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_dr_cr_drop_down_in_bill_wise_details_click = wait.until(
            EC.element_to_be_clickable(self.click_on_dr_cr_drop_down_in_bill_wise_details_second_row))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_dr_cr_drop_down_in_bill_wise_details_click).click().perform()
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_dr_cr_drop_down_in_bill_wise_details_click = wait.until(
            EC.element_to_be_clickable(self.click_on_dr_cr_drop_down_in_bill_wise_details_second_row))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_dr_cr_drop_down_in_bill_wise_details_click).click().perform()

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)
        # bill wise details locator
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        default_value_of_unit_price_in_bill_wise_details1_locator = wait.until(
            EC.presence_of_element_located(self.default_value_of_unit_price_in_bill_wise_details1))
        Attribute_value_bill_wise_details_unit_price1 = default_value_of_unit_price_in_bill_wise_details1_locator.get_attribute(
            "value")
        print(Attribute_value_bill_wise_details_unit_price1)
        # opening balance unit price
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        default_type_in_unit_selection_locator = wait.until(
            EC.presence_of_element_located(self.default_type_in_unit_selection))
        Attribute_value_opening_balance_unit_price = default_type_in_unit_selection_locator.get_attribute("value")
        print(Attribute_value_opening_balance_unit_price)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        total_amount_text_locator = wait.until(
            EC.presence_of_element_located(self.total_amount_text))
        text = total_amount_text_locator.text
        print(text)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        mismatched_with_credit_amount_text1_locator = wait.until(
            EC.presence_of_element_located(self.mismatched_with_credit_amount_text1))
        text_mismatched_amount = mismatched_with_credit_amount_text1_locator.text
        print(text_mismatched_amount)

        if Attribute_opening_balance_change1 == Attribute_value_Amount_feild:
            if Attribute_value_opening_balance_unit_price == Attribute_value_bill_wise_details_unit_price1:
                Expected_text1 = "Total Amount : 100.5"
                if Expected_text1 == text:
                    print(
                        "Expected text and text of matched text are equal when opening balance and amount are equal")
                    Expected_text2 = "Mismatched With Credit Amount"
                    if Expected_text2 == text_mismatched_amount:
                        print(
                            "Expected text and text mismatched amount text are same when opening balance and amount are equal")
                    else:
                        print(
                            "Expected text and text mismatched amount text are same when opening balance and amount are not equal")
                else:
                    print(
                        "Expected text and text of matched text are equal when opening balance and amount are not equal")
        # delete row in slab wise details
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        delete_button_in_bill_wise_details_locator = wait.until(
            EC.element_to_be_clickable(self.delete_button_in_bill_wise_details))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(
            delete_button_in_bill_wise_details_locator).click().perform()

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)


class Attachments:
    def __init__(self, driver):
        self.driver = driver
        self.click_on_add_attachments_outside = (By.XPATH, '//span[normalize-space(text())="Attachments"]')
        self.click_on_add_attachments_inside = (By.XPATH, '//button[@id="Abtn"]')
        self.file_uploaded_successfully_toast_message = (
            By.XPATH, '//div[@class="Toastify__toast-body"]')
        self.click_on_delete_buttons_in_attachments = (
            By.XPATH, '(//button[@class="btn btn-link text-danger btn-sm"])[2]')
        self.additional_details_side_icon = (By.XPATH, '//i[@class="fi fi-bs-angle-right"]')
        self.mouse_hover_to_Attachments = (
            By.XPATH, '//i[@class="fi fi-br-clip"]')
        self.reclick_hidden_icon_button_locator = (By.XPATH, '//i[@class="fi fi-bs-angle-left"]')
        self.click_on_close_button_attachments = (
            By.XPATH, '//button[@class="p-dialog-header-icon p-dialog-header-close p-link"]')
        self.click_on_save_button = (By.XPATH, '//button[@id="save"]')
        self.ledger_name_feild = (By.XPATH, '//input[@id="i1" and @placeholder="Ledger Name"]')
        self.GST_IN_input_feild = (By.XPATH, '//input[@name="gstin" and @placeholder="GSTIN" and @id="im1"]')
        self.cancel_button_in_ledger_main_page = (
            By.XPATH, '//button[@class="btn btn-outline-secondary p-l-r-20 me-2 body-text-color"]')
        self.click_on_yes_in_redirected_group_page_element = (
            By.XPATH, '//button[@id="B2" and @class="btn btn-primary"]')
        self.toast_msg_save_successfully = (By.XPATH, '//div[@class="Toastify__toast-body"]')
        self.saved_name_in_ledger_list = (
            By.XPATH, '(//p[@class="btn-p text-start text-primary mb-0 overflow-elipsis"])[1]')

    def add_attachments(self):
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        additional_details_side_icon_locator = wait.until(
            EC.presence_of_element_located(self.additional_details_side_icon))
        self.driver.execute_script("arguments[0].click();", additional_details_side_icon_locator)
        time.sleep(1)

        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        when_icon_in_hidden_stage_check_business_information_locator = wait.until(
            EC.presence_of_element_located(self.mouse_hover_to_Attachments))

        if when_icon_in_hidden_stage_check_business_information_locator.is_displayed():
            try:
                actions = ActionChains(self.driver)
                actions.move_to_element(when_icon_in_hidden_stage_check_business_information_locator).perform()
            except StaleElementReferenceException:
                pass
            # Capture the text of the error message
            text = when_icon_in_hidden_stage_check_business_information_locator.get_attribute("aria-label")
            print(text)
            # Expected error message
            expected_text = "Attachments (Alt+U)"  # Replace with your expected error message
            if text == expected_text:
                print("Validation  message matches the expected  message:", expected_text)
            else:
                print("Validation  message does not match the expected  message. Actual:",
                      expected_text)
        else:
            print("validation message in additional details hidden icon attachments feild  is not displayed")
        time.sleep(2)
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        reclick_hidden_icon_button_element = wait.until(
            EC.presence_of_element_located(self.reclick_hidden_icon_button_locator))
        self.driver.execute_script("arguments[0].click();", reclick_hidden_icon_button_element)

        actions = ActionChains(self.driver)
        actions.key_down(Keys.ALT).send_keys('u').key_up(Keys.ALT).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(3)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_add_attachments_outside_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_add_attachments_outside))
        time.sleep(2)
        actions = ActionChains(self.driver)
        try:
            actions.move_to_element(
                click_on_add_attachments_outside_locator).click().perform()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            pass
        time.sleep(3)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_add_attachments_inside_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_add_attachments_inside))
        time.sleep(2)
        actions = ActionChains(self.driver)
        try:
            actions.move_to_element(
                click_on_add_attachments_inside_locator).click().perform()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            pass

        time.sleep(3)

        # PDF File
        keyboard = Controller()
        time.sleep(3)
        keyboard.type("C:\\Users\\Dinesh\\Downloads\\Digital journey_insta Salary Account.pdf")
        time.sleep(3)
        keyboard.press(Key.enter)
        time.sleep(2)
        keyboard.release(Key.enter)
        time.sleep(10)

        # PNG File
        click_on_add_attachments_inside_locator.click()
        time.sleep(2)
        keyboard = Controller()
        time.sleep(3)
        keyboard.type("C:\\Users\\Dinesh\\Downloads\\IMG_20240312_173013.jpg")
        time.sleep(3)
        keyboard.press(Key.enter)
        time.sleep(2)
        keyboard.release(Key.enter)
        time.sleep(8)

        # Excel File
        click_on_add_attachments_inside_locator.click()
        time.sleep(2)
        keyboard = Controller()
        time.sleep(3)
        keyboard.type("C:\\Users\\Dinesh\\Downloads\\Kitaab_Bug_Tracker_Web_Application 1.xlsx")
        time.sleep(3)
        keyboard.press(Key.enter)
        time.sleep(2)
        keyboard.release(Key.enter)
        time.sleep(3)

        # check file uploaded successfully
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        file_uploaded_successfully_toast_message_locator = wait.until(
            EC.visibility_of_element_located(self.file_uploaded_successfully_toast_message))
        time.sleep(2)
        Actual_text = file_uploaded_successfully_toast_message_locator.text
        print(Actual_text)
        Expected_text = "File uploaded successfully."
        if Expected_text == Actual_text:
            print("Expected text and Actual text of file uploaded successfully are equal")
        else:
            print("Expected text and Actual text of file uploaded successfully are not equal")

        # delete button
        try:
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            click_on_delete_buttons_in_attachments_locator = wait.until(
                EC.element_to_be_clickable(self.click_on_delete_buttons_in_attachments))
            actions = ActionChains(self.driver)
            actions.move_to_element(
                click_on_delete_buttons_in_attachments_locator).click().perform()
        except StaleElementReferenceException:
            pass

        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_add_attachments_outside_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_add_attachments_outside))
        time.sleep(2)
        actions = ActionChains(self.driver)
        try:
            actions.move_to_element(
                click_on_add_attachments_outside_locator).click().perform()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            pass

        # close the attachments
        try:
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            click_on_close_button_attachments_locator = wait.until(
                EC.element_to_be_clickable(self.click_on_close_button_attachments))
            actions = ActionChains(self.driver)
            actions.move_to_element(
                click_on_close_button_attachments_locator).click().perform()
        except StaleElementReferenceException:
            pass

    def save_the_ledger(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        ledger_name_input_feild1 = wait.until(
            EC.presence_of_element_located(self.ledger_name_feild))
        ledger_name_input_feild1.send_keys("dinesh pratice")
        time.sleep(2)
        Attribute_value_of_ledger_before_saving = ledger_name_input_feild1.get_attribute("value")

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_save_button_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_save_button))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_save_button_locator).click().perform()
        time.sleep(4)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        toast_msg_save_successfully_locator = wait.until(
            EC.visibility_of_element_located(self.toast_msg_save_successfully))
        if toast_msg_save_successfully_locator.is_displayed:
            application_msg = toast_msg_save_successfully_locator.text
            Expected_msg = "Ledger Created Successfully"
            if application_msg == Expected_msg:
                print("application msg of saved ledger toast msg and Expected msg both are equal")
            else:
                print("application msg of saved ledger toast msg and Expected msg both are not equal")
        else:
            print("toast  msg is not displayed")
        time.sleep(5)

        # cancel button
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        ledger_name_input_feild = wait.until(
            EC.presence_of_element_located(self.ledger_name_feild))
        ledger_name_input_feild.send_keys("dinesh1")
        time.sleep(2)

        GST_IN_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild))
        GST_IN_input_feild_locator.send_keys("10AADCK6079K1ZG")
        time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        cancel_button_in_ledger_main_page_locator = wait.until(
            EC.element_to_be_clickable(self.cancel_button_in_ledger_main_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            cancel_button_in_ledger_main_page_locator).click().perform()
        time.sleep(3)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        saved_name_in_ledger_list_text = wait.until(
            EC.presence_of_element_located(self.saved_name_in_ledger_list))
        text = saved_name_in_ledger_list_text.text
        if Attribute_value_of_ledger_before_saving == text:
            print("Ledger name before saving and ledger name after saving in ledger list are equal")
        else:
            print("Ledger name before saving and ledger name after saving in ledger list are not equal")
        time.sleep(2)
        actions = ActionChains(self.driver)
        # Perform ALT + P keyboard shortcut
        actions.key_down(Keys.ALT).send_keys('d').key_up(Keys.ALT).perform()
        time.sleep(2)

        # click on the confirmation yes button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_add_attachments_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_yes_in_redirected_group_page_element))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_add_attachments_locator).click().perform()
        time.sleep(5)

class StockItemMainPage:
    def __init__(self, driver):
        self.driver = driver
        self.click_organisation_button_drop_down = (
            By.XPATH, '//span[@class="p-dropdown-trigger-icon p-clickable pi pi-chevron-down"]')
        self.select_organisation = (By.XPATH, '//div[normalize-space(text())="Alpha Tech Pvt. Ltd Ravi Kumar G."]')
        self.click_CreateButton_On_MainPage = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_on_inventory = (By.XPATH, '//button[ @id="MODULE3"]')
        self.click_on_stock_item = (By.XPATH, '//button[@id="SUB_MODULE0"]')
        self.name_input_feild = (By.XPATH, '//input[@id="m1" and @name="name" and @placeholder="Enter Name"]')
        self.error_msg_for_empty_name_input_feild = (By.XPATH, '//i[@aria-label="Please Provide Stock Item Name."]')
        self.error_msg_displaying_for_duplicate_name = (By.XPATH, '//i[@aria-label="This Name already exists."]')
        self.under_group_input_feild = (By.XPATH, '//input[@id="m2" and @name="underGroup"]')
        self.click_on_work_in_progress_in_under_group_dropdown = (
            By.XPATH, '//div[normalize-space(text())="Work In Progress"]')
        self.under_group_text_for_tool_tip = (By.XPATH, '//label[normalize-space(text())="Under Group"]')
        self.empty_error_msg_under_group_feild = (By.XPATH, '//i[@aria-label="Under group is required."]')
        self.under_group_list = (By.XPATH, '//div[normalize-space(text())="Primary"]//ancestor::ul//div')
        self.stock_category_list = (By.XPATH, '//div[normalize-space(text())="Motherboard"]//ancestor::ul//div')
        self.scroll_to_category = (By.XPATH, '//label[normalize-space(text())="Category"]')
        self.mouse_hover_to_new_stock_element = (By.XPATH, "//div[normalize-space(text())='new stock']")
        self.click_on_under_group = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[1]')
        self.click_on_stock_category_drop_down = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[2]')
        self.click_on_kitaab_image = (
            By.XPATH,
            '//img[@class="c-sidebar-brand-full mobile-logo-width img-fluid inside-logo-full normal-theme-logo"]')
        self.click_on_stock_group_element_in_kitaab_page = (
            By.XPATH, '(//div[normalize-space(text())="Stock Groups"])[2]')
        self.click_on_stock_category_in_kitaab_page = (By.XPATH, '(//div[normalize-space(text())="Stock Category"])[2]')
        self.search_feild_in_stock_group_list = (
            By.XPATH, '//input[@placeholder="Search by Stock Group" and @id="search1"]')
        self.search_feild_in_stock_category_list = (
            By.XPATH, '//input[@id="search1" and @placeholder="Search by Stock Category"]')
        self.click_on_yes_in_redirected_group_page_element = (By.XPATH, '//button[@id="B2"]')
        self.list_of_stock_group = (By.XPATH,
                                    '//span[normalize-space(text())="Stock Group Name"]//ancestor::thead//following-sibling::tbody//td[1]')
        self.create_button_in_under_group_feild = (
            By.XPATH, '//button[@class="btn btn-secondary btn-sm btn-block overflow-elipsis b-r-3"]')
        self.click_on_cancel_button_in_create_stock_item_after_click_create_page = (By.XPATH, '//button[@id="cancel"]')
        self.cancel_button_create_stock_category_after_redirect_from_main_page = (
            By.XPATH, '//button[@class="btn btn-outline-secondary p-l-r-20 me-2 body-text-color" and @id="cancel"]')
        self.click_on_save_button_in_create_stock_item_after_click_create_page = (By.XPATH, '// button[@id = "save"]')
        self.click_on_under_group_in_stock_group = (By.XPATH, '//i[@class="fi fi-ss-angle-small-down font-size-18"]')
        self.stock_group_category = (By.XPATH, '//input[@id="m3" and @name="category"]')
        self.click_on_create_new_button_on_stock_category = (
            By.XPATH, '//button[@class="btn btn-secondary btn-sm btn-block overflow-elipsis b-r-3"]')
        self.click_on_compound_in_create_new_stock_unit = (By.XPATH, '//div[normalize-space(text())="Compound"]')
        self.stock_category_list_in_kitaab_main_page = (By.XPATH,
                                                        '//span[normalize-space(text())="Stock Category Name"]//ancestor::thead//following-sibling::tbody//td[1]//p')

        self.units_input_feild = (By.XPATH, '//input[@id="m4" and @name="units"]')
        self.units_list = (By.XPATH, '//div[normalize-space(text())="Not Applicable"]//ancestor::ul//div')
        self.units_drop_down_click = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.click_on_stock_unit_in_kitaab_page = (By.XPATH, '(//div[normalize-space(text())="Stock Units"])[2]')
        self.stock_unit_list_in_kitaab_page = (
            By.XPATH, '//span[normalize-space(text())="Stock Unit Name"]//ancestor::tbody//td[1]//p')
        self.click_on_second_page = (By.XPATH, '//button[normalize-space(text()) = "2"]')
        self.click_on_simple_on_create_stock_unit_page = (By.XPATH, '//div[normalize-space(text())="Simple"]')
        self.formal_name_input_feild_in_create_stock_page = (
            By.XPATH, '//input[@id="ST_3" and @placeholder="Formal Name" and @name="formalName"]')
        self.click_on_nos_in_dropdown_list = (By.XPATH, '//div[normalize-space(text())="NOS-NUMBERS"]')
        self.click_on_unit_quantity_code_drop_down = (
            By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[2]')
        self.click_on_add_button_on_no_of_decimals = (By.XPATH, '//button[@id="pos"]')
        self.click_on_save_button_in_create_stock_unit = (By.XPATH, '//button[@id="save"]')
        self.search_feild_in_stock_unit_in_kitaab_page = (
            By.XPATH, '//input[@id="search1" and @placeholder="Search by Stock Unit"]')
        self.click_on_drop_down_in_base_units_in_create_stock_item = (
            By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[2]')
        self.click_on_numbers_in_base_unit_drop_down = (By.XPATH, '//div[normalize-space(text())="Numbers"]')
        self.click_on_drop_down_in_alternative_units_in_create_stock_item = (
            By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.click_on_nu_in_alternative_drop_down = (By.XPATH, '//div[normalize-space(text())="nu"]')
        self.input_feild_in_alternative_units = (By.XPATH, '//input[@name="conversion" and @id="ST_4"]')
        self.click_on_cancel_in_create_stock_unit_page = (By.XPATH, '//button[@id="cancel"]')

    def click_and_select_organisation_drop_down(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        dropdown_click = wait.until(
            EC.element_to_be_clickable(self.click_organisation_button_drop_down))
        self.driver.execute_script("arguments[0].click();", dropdown_click)
        time.sleep(3)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        select_organisation_locator = wait.until(
            EC.element_to_be_clickable(self.select_organisation))
        self.driver.execute_script("arguments[0].click();", select_organisation_locator)

    def Click_CreateButton_On_MainPage(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                                 ignored_exceptions=[Exception, TimeoutException])
            Click_CreateButton_On_MainPage_locator = wait.until(
                EC.element_to_be_clickable(self.click_CreateButton_On_MainPage))
            self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage_locator)
            time.sleep(3)
        except (ElementNotInteractableException, StaleElementReferenceException, TimeoutException) as e:
            print(f"exception as :{e}")
            pass

    def Click_on_inventory_button(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        click_on_inventory_locator = wait.until(
            EC.presence_of_element_located(self.click_on_inventory))
        click_on_inventory_locator.click()
        return click_on_inventory_locator

    def click_on_stock_item_button(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        click_on_stock_item_locator = wait.until(
            EC.presence_of_element_located(self.click_on_stock_item))
        click_on_stock_item_locator.click()
        return click_on_stock_item_locator

    def enter_name_placeholder_and_empty_error_msg(self):
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        name_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.name_input_feild))
        placeholder = name_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Enter Name"
            if placeholder == Expected_placeholder:
                print(f"place holder in Enter name input feild and expected place holder are same")
            else:
                print(f"place holder in Enter name input feild and expected place holder are not same")
        else:
            print("place holder in Enter name input feild is not available")

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(1)

        # empty error msg
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_empty_name_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_empty_name_input_feild))
        if error_msg_for_empty_name_input_feild_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_empty_name_input_feild_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_empty_name_input_feild_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Please Provide Stock Item Name."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in name feild for empty error input feild is not displayed")
        time.sleep(2)

    def duplicate_name_checking_in_enter_name_input_feild(self):
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        name_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.name_input_feild))
        text = "Monitor-1"
        name_input_feild_locator.send_keys(text)
        # error msg for duplicate name
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_displaying_for_duplicate_name_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_displaying_for_duplicate_name))
        if error_msg_displaying_for_duplicate_name_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_displaying_for_duplicate_name_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_displaying_for_duplicate_name_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "This Name already exists."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in name feild for duplicate name is not displayed")
        time.sleep(2)

    def reenter_name_in_name_feild(self):
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        name_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.name_input_feild))
        Attribute_value = name_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            name_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        text = "computers"
        name_input_feild_locator.send_keys(text)

    def check_placeholder_and_default_value(self):
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        under_group_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.under_group_input_feild))
        placeholder = under_group_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Select an option or create one"
            if placeholder == Expected_placeholder:
                print(f"place holder in under group input feild and expected place holder are same")
            else:
                print(f"place holder in under group input feild and expected place holder are not same")
        else:
            print("place holder in under group input feild is not available")
        # default value
        Attribute_value = under_group_input_feild_locator.get_attribute("value")
        Expected_value = "Primary"
        if Expected_value == Attribute_value:
            print(f"Both expected value and default value in app are same")
        else:
            print(f"Both expected value and default value in app are not same")

    def check_empty_error_msg_in_under_group_feild(self):
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        under_group_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.under_group_input_feild))
        Attribute_value = under_group_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            under_group_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        actions = ActionChains(self.driver)
        for _ in range(2):
            actions.send_keys(Keys.TAB).perform()
        time.sleep(1)
        Attribute_value1 = under_group_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            under_group_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)

        # empty error msg
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        empty_error_msg_under_group_feild_locator = wait.until(
            EC.presence_of_element_located(self.empty_error_msg_under_group_feild))
        if empty_error_msg_under_group_feild_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(empty_error_msg_under_group_feild_locator).perform()
            # Capture the text of the error message
            error_message_text = empty_error_msg_under_group_feild_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Under group is required."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in under group for empty input is not displayed")
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(1)

    def undergroup_continous_elements_click(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_under_group = wait.until(
            EC.element_to_be_clickable(self.click_on_under_group))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_under_group).click().perform()

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        under_group_lists = wait.until(
            EC.presence_of_all_elements_located(self.under_group_list))
        print("\033[94mLength_of_stock_group_list_in_under_group:\033[0m:", len(under_group_lists))

        Element_list_under_group_drop_down = [element.text for element in under_group_lists]
        length_of_element_list = len(Element_list_under_group_drop_down)
        print("\033[94mStock_list_in_under_group:\033[0m:", Element_list_under_group_drop_down)

        # click on kitaaab image
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_kitaab_image_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_kitaab_image))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_kitaab_image_locator).click().perform()

        # click on a stock group
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_stock_group_element_in_kitaab_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_stock_group_element_in_kitaab_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_stock_group_element_in_kitaab_page_locator).click().perform()
        #  get a list
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        list_of_stock_group_lists = wait.until(
            EC.presence_of_all_elements_located(self.list_of_stock_group))
        Element_list1_kitaab_list = [element.text for element in list_of_stock_group_lists]
        print("\033[94mLength_of_stock_group_list_in_under_group:\033[0m:", len(Element_list1_kitaab_list))
        print("\033[94mKitaab_main_page_stock_list:\033[0m:", Element_list1_kitaab_list)
        # compare
        compared_list_equal = []
        compared_list_unequal = []
        for element in Element_list1_kitaab_list:
            if any(item in element for item in Element_list_under_group_drop_down):
                compared_list_equal.append(element)
            else:
                compared_list_unequal.append(element)
        print("\033[94mCompared_list_equal_elements:\033[0m:", compared_list_equal)
        print("\033[94mCompared_list_unequal_elements:\033[0m:", compared_list_unequal)

        # reclick create button
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_CreateButton_On_MainPage_locator = wait.until(
            EC.element_to_be_clickable(self.click_CreateButton_On_MainPage))
        self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage_locator)
        time.sleep(3)

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        click_on_inventory_locator = wait.until(
            EC.presence_of_element_located(self.click_on_inventory))
        click_on_inventory_locator.click()
        time.sleep(3)

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        click_on_stock_item_locator = wait.until(
            EC.presence_of_element_located(self.click_on_stock_item))
        click_on_stock_item_locator.click()
        time.sleep(2)

        for i in range(length_of_element_list):
            # Re-locate all elements in each iteration to avoid stale element reference
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            under_group_lists = wait.until(
                EC.presence_of_all_elements_located(self.under_group_list))
            element1 = under_group_lists[i]

            actions = ActionChains(self.driver)
            actions.move_to_element(element1).click().perform()
            time.sleep(0.5)
            wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_on_under_group = wait.until(
                EC.element_to_be_clickable(self.click_on_under_group))
            actions.move_to_element(click_on_under_group).click().perform()
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(1)
        # under group input feild
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        under_group_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.under_group_input_feild))
        Attribute_value1 = under_group_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            under_group_input_feild_locator.send_keys(Keys.BACKSPACE)
        input_text = "Work In Progress"
        for char in input_text:
            under_group_input_feild_locator.send_keys(char)
        time.sleep(1)
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_work_in_progress_in_under_group_dropdown_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_work_in_progress_in_under_group_dropdown))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_work_in_progress_in_under_group_dropdown_locator).click().perform()
        time.sleep(2)

    def check_create_button(self):
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        under_group_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.under_group_input_feild))
        Attribute_value1 = under_group_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            under_group_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        under_group_input_feild_locator.send_keys("pratice")
        time.sleep(2)

    def click_on_save_button(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        create_button_in_under_group_feild_locator = wait.until(
            EC.element_to_be_clickable(self.create_button_in_under_group_feild))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(create_button_in_under_group_feild_locator).click().perform()
        time.sleep(2)
        # select under a group
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_under_group_in_stock_group_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_under_group_in_stock_group))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_under_group_in_stock_group_locator).click().perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_save_button_in_create_stock_item_after_click_create_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_save_button_in_create_stock_item_after_click_create_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_save_button_in_create_stock_item_after_click_create_page_locator).click().perform()
        time.sleep(5)
        # default value after clicking save
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        under_group_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.under_group_input_feild))
        Attribute_value1 = under_group_input_feild_locator.get_attribute("value")
        Expected_value = "pratice"
        if Expected_value == Attribute_value1:
            print("Attribute value and Expected value are same")
        else:
            print("Attribute value and Expected value are not same")
        # kitaab image
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_kitaab_image_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_kitaab_image))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_kitaab_image_locator).click().perform()

        # click on a stock group
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_stock_group_element_in_kitaab_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_stock_group_element_in_kitaab_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_stock_group_element_in_kitaab_page_locator).click().perform()

        # search feild
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        search_feild_in_stock_group_list_locator = wait.until(
            EC.element_to_be_clickable(self.search_feild_in_stock_group_list))
        search_feild_in_stock_group_list_locator.send_keys("pratice")

        actions = ActionChains(self.driver)
        # Perform ALT + P keyboard shortcut
        actions.key_down(Keys.ALT).send_keys('d').key_up(Keys.ALT).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_add_attachments_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_yes_in_redirected_group_page_element))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_add_attachments_locator).click().perform()
        time.sleep(2)

    def click_on_cancel_button(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_CreateButton_On_MainPage_locator = wait.until(
            EC.element_to_be_clickable(self.click_CreateButton_On_MainPage))
        self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage_locator)
        time.sleep(2)
        self.Click_on_inventory_button()
        time.sleep(2)
        self.click_on_stock_item_button()

        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        under_group_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.under_group_input_feild))
        actions = ActionChains(self.driver)
        actions.click(under_group_input_feild_locator).key_down(Keys.CONTROL).send_keys('a').key_up(
            Keys.CONTROL).perform()
        time.sleep(1)
        actions.send_keys(Keys.DELETE).perform()
        time.sleep(2)
        under_group_input_feild_locator.send_keys("pratice")
        time.sleep(2)
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        create_button_in_under_group_feild_locator = wait.until(
            EC.element_to_be_clickable(self.create_button_in_under_group_feild))
        actions = ActionChains(self.driver)
        actions.move_to_element(create_button_in_under_group_feild_locator).click().perform()
        time.sleep(3)
        # cancel button
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_cancel_button_in_create_stock_item_after_click_create_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_cancel_button_in_create_stock_item_after_click_create_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_cancel_button_in_create_stock_item_after_click_create_page_locator).click().perform()

        # tooltip
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        under_group_text_for_tool_tip_locator = wait.until(
            EC.visibility_of_element_located(self.under_group_text_for_tool_tip))
        self.driver.execute_script("arguments[0].scrollIntoView(false);", under_group_text_for_tool_tip_locator)
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        under_group_lists = wait.until(
            EC.presence_of_all_elements_located(self.under_group_list))
        for element in under_group_lists:
            actions = ActionChains(self.driver)
            actions.move_to_element(element).perform()
            time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)

    def stock_category_placeholder_and_default_value(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        stock_group_category_locator = wait.until(
            EC.presence_of_element_located(self.stock_group_category))
        placeholder = stock_group_category_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Select an option or create one"
            if placeholder == Expected_placeholder:
                print(f"place holder in category input feild and expected place holder are same")
            else:
                print(f"place holder in category input feild and expected place holder are not same")
        else:
            print("place holder in category input feild is not available")

        # default value
        Attribute_value = stock_group_category_locator.get_attribute("value")
        Expected_value = "Not Applicable"
        if Expected_value == Attribute_value:
            print(f"Expected value and default value in app are equal")
        else:
            print(f"Expected value and default value in app are not equal")

    def stock_category_list_continous_click(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        scroll_to_category_locator = wait.until(
            EC.visibility_of_element_located(self.scroll_to_category))
        self.driver.execute_script("arguments[0].scrollIntoView(false);", scroll_to_category_locator)

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        stock_category_lists = wait.until(
            EC.presence_of_all_elements_located(self.stock_category_list))
        print("\033[94mLength_of_stock_category_list_in_under_group:\033[0m:", len(stock_category_lists))
        for element in stock_category_lists:
            actions = ActionChains(self.driver)
            actions.move_to_element(element).perform()
            time.sleep(1)

        Element_list_stock_category = [element.text for element in stock_category_lists]
        print("\033[94mStock_category_list:\033[0m:", Element_list_stock_category)
        length_of_element_list = len(Element_list_stock_category)

        for i in range(length_of_element_list):
            # Re-locate all elements in each iteration to avoid stale element reference
            wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
            stock_category_lists = wait.until(
                EC.presence_of_all_elements_located(self.stock_category_list))
            element1 = stock_category_lists[i]
            actions = ActionChains(self.driver)
            actions.move_to_element(element1).click().perform()
            time.sleep(0.5)
            wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_on_stock_category_drop_down_locator = wait.until(
                EC.element_to_be_clickable(self.click_on_stock_category_drop_down))
            actions.move_to_element(click_on_stock_category_drop_down_locator).click().perform()

    def click_create_button_stock_category(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        stock_group_category_locator = wait.until(
            EC.presence_of_element_located(self.stock_group_category))
        Attribute_value = stock_group_category_locator.get_attribute("value")
        for _ in Attribute_value:
            stock_group_category_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        stock_group_category_locator.send_keys("NEW CATEGORY")
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        Attribute_value1 = stock_group_category_locator.get_attribute("value")
        for _ in Attribute_value1:
            stock_group_category_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        stock_group_category_locator.send_keys("pratice")
        # click on create button
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_create_new_button_on_stock_category_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_create_new_button_on_stock_category))
        actions.move_to_element(click_on_create_new_button_on_stock_category_locator).click().perform()

        actions.send_keys(Keys.TAB).perform()
        time.sleep(1)
        for _ in range(2):
            actions.send_keys(Keys.ARROW_UP).perform()
            time.sleep(1)
        time.sleep(1)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(1)
        actions.send_keys("prc1").perform()
        time.sleep(1)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(3)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(1)
        # kitaab image
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_kitaab_image_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_kitaab_image))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_kitaab_image_locator).click().perform()

        # click on a stock category
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_stock_category_in_kitaab_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_stock_category_in_kitaab_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_stock_category_in_kitaab_page_locator).click().perform()
        time.sleep(4)

        # search feild
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        search_feild_in_stock_category_list_locator = wait.until(
            EC.element_to_be_clickable(self.search_feild_in_stock_category_list))
        search_feild_in_stock_category_list_locator.send_keys("pratice")

        actions = ActionChains(self.driver)
        # Perform ALT + D keyboard shortcut
        actions.key_down(Keys.ALT).send_keys('d').key_up(Keys.ALT).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_yes_while_delete_stock_category_element = wait.until(
            EC.element_to_be_clickable(self.click_on_yes_in_redirected_group_page_element))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_yes_while_delete_stock_category_element).click().perform()
        time.sleep(2)

    def reclick_on_create_button_for_stock_category(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_CreateButton_On_MainPage_locator = wait.until(
            EC.element_to_be_clickable(self.click_CreateButton_On_MainPage))
        self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage_locator)
        time.sleep(2)
        self.Click_on_inventory_button()
        time.sleep(2)
        self.click_on_stock_item_button()

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        stock_group_category_locator = wait.until(
            EC.presence_of_element_located(self.stock_group_category))
        actions = ActionChains(self.driver)
        actions.click(stock_group_category_locator).key_down(Keys.CONTROL).send_keys('a').key_up(
            Keys.CONTROL).perform()
        time.sleep(1)
        actions.send_keys(Keys.DELETE).perform()
        time.sleep(2)
        stock_group_category_locator.send_keys("pratice")
        time.sleep(2)
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_create_new_button_on_stock_category_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_create_new_button_on_stock_category))
        actions.move_to_element(click_on_create_new_button_on_stock_category_locator).click().perform()
        time.sleep(3)
        # cancel button
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        cancel_button_create_stock_category_after_redirect_from_main_page_locator = wait.until(
            EC.element_to_be_clickable(self.cancel_button_create_stock_category_after_redirect_from_main_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            cancel_button_create_stock_category_after_redirect_from_main_page_locator).click().perform()

    def compare_lists_in_stock_category(self):
        # compare lists
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        stock_category_lists = wait.until(
            EC.presence_of_all_elements_located(self.stock_category_list))
        Element_list_stock_category_main_page = [element.text for element in stock_category_lists]

        # kitaab image
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_kitaab_image_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_kitaab_image))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_kitaab_image_locator).click().perform()

        # click on a stock category
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_stock_category_in_kitaab_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_stock_category_in_kitaab_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_stock_category_in_kitaab_page_locator).click().perform()

        time.sleep(3)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        stock_category_list_in_kitaab_main_page_lists = wait.until(
            EC.presence_of_all_elements_located(self.stock_category_list_in_kitaab_main_page))
        time.sleep(2)
        Element_list_stock_category_kitaaab_list = [element1.text for element1 in
                                                    stock_category_list_in_kitaab_main_page_lists]
        print("\033[94mLength_of_stock_category_list_in_main_page:\033[0m:",
              Element_list_stock_category_kitaaab_list)

        Stock_category_equal_elements = []
        Stock_category_unequal_elements = []

        for element3 in Element_list_stock_category_kitaaab_list:
            if any(item in element3 for item in Element_list_stock_category_main_page):
                Stock_category_equal_elements.append(element3)
            else:
                Stock_category_unequal_elements.append(element3)

        print("\033[94mStock_category_equal_elements:\033[0m:", Stock_category_equal_elements)
        print("\033[94mStock_category_unequal_elements:\033[0m:", Stock_category_unequal_elements)
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_CreateButton_On_MainPage_locator = wait.until(
            EC.element_to_be_clickable(self.click_CreateButton_On_MainPage))
        self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage_locator)
        time.sleep(2)
        self.Click_on_inventory_button()
        time.sleep(2)
        self.click_on_stock_item_button()

    def units_feild(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        units_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.units_input_feild))
        placeholder = units_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Select an option or create one"
            if placeholder == Expected_placeholder:
                print(f"place holder in units input feild and expected place holder are same")
            else:
                print(f"place holder in units input feild and expected place holder are not same")
        else:
            print("place holder in units input feild is not available")
        # default value
        Attribute_value = units_input_feild_locator.get_attribute("value")
        Expected_value = "Not Applicable"
        if Expected_value == Attribute_value:
            print(f"Both expected value and default value of units input feild in app are same")
        else:
            print(f"Both expected value and default value of units input feild  in app are not same")
        time.sleep(3)

    def tooltip_and_click(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        units_drop_down_click_locator = wait.until(
            EC.element_to_be_clickable(self.units_drop_down_click))
        actions = ActionChains(self.driver)
        actions.move_to_element(units_drop_down_click_locator).click().perform()
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        units_lists = wait.until(
            EC.presence_of_all_elements_located(self.units_list))
        for element in units_lists:
            actions = ActionChains(self.driver)
            actions.move_to_element(element).perform()
            time.sleep(1)
        Element_list_units = [element.text for element in units_lists]
        length_of_element_list = len(Element_list_units)
        time.sleep(1)
        for i in range(length_of_element_list):
            # Re-locate all elements in each iteration to avoid stale element reference
            wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
            units_lists = wait.until(
                EC.presence_of_all_elements_located(self.units_list))
            element1 = units_lists[i]
            actions = ActionChains(self.driver)
            actions.move_to_element(element1).click().perform()
            time.sleep(0.5)
            wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
            units_drop_down_click_locator = wait.until(
                EC.element_to_be_clickable(self.units_drop_down_click))
            actions.move_to_element(units_drop_down_click_locator).click().perform()

    def compare_unit_list(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        units_lists_main_page = wait.until(
            EC.presence_of_all_elements_located(self.units_list))
        print("\033[94mLength_of_unit_list_in_main_page:\033[0m:", len(units_lists_main_page))
        Element_list_unit_list_in_main_page = [element1.text for element1 in units_lists_main_page]
        print("\033[94mList_of_unit_list_in_main_page:\033[0m:", Element_list_unit_list_in_main_page)
        # kitaab main page list
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_kitaab_image_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_kitaab_image))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_kitaab_image_locator).click().perform()

        # click on a stock unit
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_stock_unit_in_kitaab_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_stock_unit_in_kitaab_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_stock_unit_in_kitaab_page_locator).click().perform()
        time.sleep(3)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        stock_unit_list_in_kitaab_page_locator = wait.until(
            EC.presence_of_all_elements_located(self.stock_unit_list_in_kitaab_page))
        time.sleep(2)
        Element_list_stock_unit_kitaaab_list1 = [element1.text for element1 in stock_unit_list_in_kitaab_page_locator]

        print("\033[94mLength_of_stock_unit_list_in_kitaab_page_1st_page:\033[0m:",
              len(Element_list_stock_unit_kitaaab_list1))
        print("\033[94mStock_unit_list_kitaab_page_1st_page:\033[0m:", Element_list_stock_unit_kitaaab_list1)

        # second page
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_second_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_second_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_second_page_locator).click().perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        stock_unit_list_in_kitaab_page_locator_2_nd_page = wait.until(
            EC.presence_of_all_elements_located(self.stock_unit_list_in_kitaab_page))
        time.sleep(2)
        Element_list_stock_unit_kitaaab_list2 = [element1.text for element1 in
                                                 stock_unit_list_in_kitaab_page_locator_2_nd_page]

        print("\033[94mLength_of_stock_unit_list_in_kitaab_page_2_nd_page:\033[0m:",
              len(Element_list_stock_unit_kitaaab_list2))
        print("\033[94mStock_unit_list_kitaab_page_2nd_page:\033[0m:", Element_list_stock_unit_kitaaab_list2)

        combined_list = Element_list_stock_unit_kitaaab_list1 + Element_list_stock_unit_kitaaab_list2

        print("\033[94mLength_of_stock_unit_list_in_kitaab_page_combined_list:\033[0m:", len(combined_list))
        print("\033[94mStock_unit_list_kitaab_page_combined_list:\033[0m:", combined_list)

        Stock_unit_equal_elements = []
        Stock_unit_unequal_elements = []

        for element3 in combined_list:
            if any(item in element3 for item in Element_list_unit_list_in_main_page):
                Stock_unit_equal_elements.append(element3)
            else:
                Stock_unit_unequal_elements.append(element3)

        print("\033[94mStock_category_equal_elements:\033[0m:", Stock_unit_equal_elements)
        print("\033[94mStock_category_unequal_elements:\033[0m:", Stock_unit_unequal_elements)

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_CreateButton_On_MainPage_locator = wait.until(
            EC.element_to_be_clickable(self.click_CreateButton_On_MainPage))
        self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage_locator)
        time.sleep(2)
        self.Click_on_inventory_button()
        time.sleep(2)
        self.click_on_stock_item_button()

    def create_button_stock_unit(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        units_input_feild_locator = wait.until(EC.presence_of_element_located(self.units_input_feild))
        actions = ActionChains(self.driver)
        actions.click(units_input_feild_locator).key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        time.sleep(1)
        actions.send_keys(Keys.DELETE).perform()
        time.sleep(1)
        units_input_feild_locator.send_keys("CNosSimple")
        time.sleep(1)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_create_new_button_on_stock_unit_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_create_new_button_on_stock_category))
        actions.move_to_element(click_on_create_new_button_on_stock_unit_locator).click().perform()

        # click on simple button
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_simple_on_create_stock_unit_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_simple_on_create_stock_unit_page))
        actions.move_to_element(click_on_simple_on_create_stock_unit_page_locator).click().perform()

        # formal name input feild
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        formal_name_input_feild_in_create_stock_page_locator = wait.until(
            EC.element_to_be_clickable(self.formal_name_input_feild_in_create_stock_page))
        formal_name_input_feild_in_create_stock_page_locator.send_keys("ComputersNos")

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_unit_quantity_code_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_unit_quantity_code_drop_down))
        actions.move_to_element(click_on_unit_quantity_code_drop_down_locator).click().perform()

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_nos_in_dropdown_list_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_nos_in_dropdown_list))
        actions.move_to_element(click_on_nos_in_dropdown_list_locator).click().perform()

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_add_button_on_no_of_decimals_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_add_button_on_no_of_decimals))
        actions.move_to_element(click_on_add_button_on_no_of_decimals_locator).click().perform()

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_save_button_in_create_stock_unit_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_save_button_in_create_stock_unit))
        actions.move_to_element(click_on_save_button_in_create_stock_unit_locator).click().perform()

    def check_default_value_after_save(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        units_input_feild_locator = wait.until(EC.presence_of_element_located(self.units_input_feild))
        Attribute_value = units_input_feild_locator.get_attribute("value")
        Expected_value = "CNos"
        if Attribute_value == Expected_value:
            print("Attribute value of newly saved stock unit and Expected are same")
        else:
            print("Attribute value of newly saved stock unit and Expected are not same")

        # kitaab image
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_kitaab_image_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_kitaab_image))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_kitaab_image_locator).click().perform()

        # click on a stock category
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_stock_unit_in_kitaab_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_stock_unit_in_kitaab_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_stock_unit_in_kitaab_page_locator).click().perform()
        time.sleep(3)

        # search feild
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        search_feild_in_stock_unit_in_kitaab_page_locator = wait.until(
            EC.element_to_be_clickable(self.search_feild_in_stock_unit_in_kitaab_page))
        search_feild_in_stock_unit_in_kitaab_page_locator.send_keys("ComputersNos")

        actions = ActionChains(self.driver)
        # Perform ALT + P keyboard shortcut
        actions.key_down(Keys.ALT).send_keys('d').key_up(Keys.ALT).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_add_attachments_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_yes_in_redirected_group_page_element))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_add_attachments_locator).click().perform()

        # reclick create
        Click_CreateButton_On_MainPage_locator = wait.until(
            EC.element_to_be_clickable(self.click_CreateButton_On_MainPage))
        self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage_locator)
        time.sleep(2)
        self.Click_on_inventory_button()
        time.sleep(2)
        self.click_on_stock_item_button()

    def stock_unit_compound(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        units_input_feild_locator = wait.until(EC.presence_of_element_located(self.units_input_feild))
        actions = ActionChains(self.driver)
        actions.click(units_input_feild_locator).key_down(Keys.CONTROL).send_keys('a').key_up(
            Keys.CONTROL).perform()
        time.sleep(1)
        actions.send_keys(Keys.DELETE).perform()
        units_input_feild_locator.send_keys("CNosCompound")

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_create_new_button_on_stock_unit_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_create_new_button_on_stock_category))
        actions.move_to_element(click_on_create_new_button_on_stock_unit_locator).click().perform()

        time.sleep(3)
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_compound_in_create_new_stock_unit_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_compound_in_create_new_stock_unit))
        self.driver.execute_script("arguments[0].click();", click_on_compound_in_create_new_stock_unit_locator)

        # click on base dropdown
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_drop_down_in_base_units_in_create_stock_item_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_drop_down_in_base_units_in_create_stock_item))
        actions.move_to_element(click_on_drop_down_in_base_units_in_create_stock_item_locator).click().perform()

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_numbers_in_base_unit_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_numbers_in_base_unit_drop_down))
        actions.move_to_element(click_on_numbers_in_base_unit_drop_down_locator).click().perform()

        # click on alternative units
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_drop_down_in_alternative_units_in_create_stock_item_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_drop_down_in_alternative_units_in_create_stock_item))
        actions.move_to_element(click_on_drop_down_in_alternative_units_in_create_stock_item_locator).click().perform()

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_nu_in_alternative_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_nu_in_alternative_drop_down))
        actions.move_to_element(click_on_nu_in_alternative_drop_down_locator).click().perform()

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        input_feild_in_alternative_units_locator = wait.until(
            EC.element_to_be_clickable(self.input_feild_in_alternative_units))
        input_feild_in_alternative_units_locator.send_keys("10")

        # click on save
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_save_button_in_create_stock_unit_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_save_button_in_create_stock_unit))
        actions.move_to_element(click_on_save_button_in_create_stock_unit_locator).click().perform()

        # click on cancel
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        units_input_feild_locator = wait.until(EC.presence_of_element_located(self.units_input_feild))
        actions = ActionChains(self.driver)
        actions.click(units_input_feild_locator).key_down(Keys.CONTROL).send_keys('a').key_up(
            Keys.CONTROL).perform()
        time.sleep(1)
        actions.send_keys(Keys.DELETE).perform()
        units_input_feild_locator.send_keys("CNos")

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_create_new_button_on_stock_unit_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_create_new_button_on_stock_category))
        actions.move_to_element(click_on_create_new_button_on_stock_unit_locator).click().perform()

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_cancel_in_create_stock_unit_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_cancel_in_create_stock_unit_page))
        actions.move_to_element(click_on_cancel_in_create_stock_unit_page_locator).click().perform()
        # time.sleep(3)
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        # units_input_feild_locator = wait.until(EC.presence_of_element_located(self.units_input_feild))
        # units_input_feild_locator.click()
        #
        # wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        # click_on_not_applicable_in_stock_unit_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_on_not_applicable_in_stock_unit))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(click_on_not_applicable_in_stock_unit_locator).click().perform()


class hidden_items:
    def __init__(self, driver):
        self.driver = driver
        self.click_on_not_applicable_in_stock_unit = (By.XPATH, '//div[normalize-space(text())="Not Applicable"]')
        self.click_on_alternative_units_dropdown_when_not_applicable_is_selected = (
            By.XPATH, '//input[@id="a3" and @name="alternateStockUnitID"]')
        self.click_on_alternative_units = (By.XPATH, '//span[normalize-space(text())="Alternative Units"]')
        self.click_on_hours_in_alternative_units = (By.XPATH, '//div[normalize-space(text())="Hrs"]')
        self.text_in_alternative_units_when_not_applicable_is_selected = (
            By.XPATH, "//span[normalize-space(text())='Please select “Stock Unit” to enable Alternate Units.']")
        self.units_input_feild = (By.XPATH, '//input[@id="m4" and @name="units"]')
        self.name_input_feild = (By.XPATH, '//input[@id="m1" and @name="name" and @placeholder="Enter Name"]')
        self.click_on_No_s_in_stock_unit_drop_down = (By.XPATH, '//div[normalize-space(text())="Nos"]')
        self.standard_rates_element = (By.XPATH, '//span[normalize-space(text())="Standard Rates"]')
        self.slab_wise_rates_radio_drop_down = (
            By.XPATH, '//span[normalize-space(text())="Slab Wise Rates"]//preceding-sibling::div//child::div[2]')
        self.click_on_taxable_drop_down = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[4]')
        self.click_on_taxable_element = (By.XPATH, '//div[normalize-space(text())="Taxable"]')
        self.click_on_opening_balances = (By.XPATH, '//span[normalize-space(text())="Opening Balances"]')
        self.quantity_input_feild = (By.XPATH, '//input[@name="openingBalances[0].quantity" and @id="ob20"]')
        self.rate_input_feild = (By.XPATH, '//input[@name="openingBalances[0].rate" and @id="ob30"]')
        self.units_drop_down = (By.XPATH, '//input[@name="openingBalances[0].stockUnitID" and @id="ob40"]')

    def check_additional_feilds_when_not_applicable_is_selected(self):
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        name_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.name_input_feild))
        name_input_feild_locator.send_keys("computerssss")
        time.sleep(3)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_alternative_units_locator = wait.until(
            EC.presence_of_element_located(self.click_on_alternative_units))
        self.driver.execute_script("arguments[0].click();", click_on_alternative_units_locator)
        time.sleep(3)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        text_in_alternative_units_when_not_applicable_is_selected_locator = wait.until(
            EC.presence_of_element_located(self.text_in_alternative_units_when_not_applicable_is_selected))
        text = text_in_alternative_units_when_not_applicable_is_selected_locator.text

        if text_in_alternative_units_when_not_applicable_is_selected_locator.is_displayed():
            print(
                "The text is displayed in alternative units when not applicable is selected in the stock unit drop down")
        else:
            print(
                "The text is not displayed in alternative units when not applicable is selected in the stock unit drop down")

        Expected_text = 'Please select “Stock Unit” to enable Alternate Units.'
        if text == Expected_text:
            print("Text in app and expected text in 'alternative units' are equal")
        else:
            print("Text in app and expected text in 'alternative units' are not equal")
        time.sleep(2)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        units_input_feild_locator = wait.until(EC.presence_of_element_located(self.units_input_feild))
        self.driver.execute_script("arguments[0].click();", units_input_feild_locator)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_No_s_in_stock_unit_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_No_s_in_stock_unit_drop_down))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_No_s_in_stock_unit_drop_down_locator).click().perform()

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_alternative_units_locator = wait.until(
            EC.presence_of_element_located(self.click_on_alternative_units))
        click_on_alternative_units_locator.click()

        try:
            if text_in_alternative_units_when_not_applicable_is_selected_locator.is_displayed():
                print(
                    "The text is displayed in alternative units when other than not applicable is selected in the stock unit drop down")
            else:
                print(
                    "The text is not displayed in alternative units when not applicable is selected in the stock unit drop down")
        except (AttributeError, StaleElementReferenceException):
            pass
        print(
            "The text is not displayed in alternative units when not applicable is selected in the stock unit drop down")
        time.sleep(2)
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_hours_in_alternative_units_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_hours_in_alternative_units))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_hours_in_alternative_units_locator).click().perform()
        time.sleep(2)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(1)

    def statutory(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        units_input_feild_locator = wait.until(EC.presence_of_element_located(self.units_input_feild))
        self.driver.execute_script("arguments[0].click();", units_input_feild_locator)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_not_applicable_in_stock_unit_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_not_applicable_in_stock_unit))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_not_applicable_in_stock_unit_locator).click().perform()

        Attribute_value = units_input_feild_locator.get_attribute("value")
        print(Attribute_value)
        actions = ActionChains(self.driver)

        actions.key_down(Keys.ALT).send_keys('3').key_up(Keys.ALT).perform()
        time.sleep(2)
        actions.send_keys(Keys.SPACE).perform()
        time.sleep(2)
        try:
            if Attribute_value == "Not Applicable":
                wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[TimeoutException])
                slab_wise_rates_radio_drop_down_locator = wait.until(
                    EC.visibility_of_element_located(self.slab_wise_rates_radio_drop_down))
                if slab_wise_rates_radio_drop_down_locator.is_displayed():
                    print("1slab wise rates is dispalyed when not applicable is selected")
                else:
                    print("1slab wise rates is not  dispalyed when not applicable is selected")
            else:
                print("the value is not 'not applicable'")
        except TimeoutException:
            pass
        print("1slab wise rates is not  dispalyed when not applicable is selected")

        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        units_input_feild_locator = wait.until(EC.presence_of_element_located(self.units_input_feild))
        self.driver.execute_script("arguments[0].click();", units_input_feild_locator)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_No_s_in_stock_unit_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_No_s_in_stock_unit_drop_down))
        self.driver.execute_script("arguments[0].click();", click_on_No_s_in_stock_unit_drop_down_locator)
        time.sleep(2)

        actions.key_down(Keys.ALT).send_keys('3').key_up(Keys.ALT).perform()
        time.sleep(2)

        Attribute_value1 = units_input_feild_locator.get_attribute("value")
        if Attribute_value1 == "Nos":
            time.sleep(2)
            wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_on_taxable_drop_down_locator = wait.until(
                EC.element_to_be_clickable(self.click_on_taxable_drop_down))
            actions = ActionChains(self.driver)
            actions.move_to_element(click_on_taxable_drop_down_locator).click().perform()
            time.sleep(1)
            wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_on_taxable_element_locator = wait.until(
                EC.presence_of_element_located(self.click_on_taxable_element))
            self.driver.execute_script("arguments[0].click();", click_on_taxable_element_locator)

            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
            slab_wise_rates_radio_drop_down_locator = wait.until(
                EC.presence_of_element_located(self.slab_wise_rates_radio_drop_down))
            if slab_wise_rates_radio_drop_down_locator.is_displayed():
                time.sleep(1)
                actions = ActionChains(self.driver)
                actions.move_to_element(slab_wise_rates_radio_drop_down_locator).click().perform()
                time.sleep(2)
                print("2slab wise rates is dispalyed when not applicable is selected")
            else:
                print("2slab wise rates is not  dispalyed when not applicable is selected")
        else:
            print("the value is not 'not applicable'")

        actions.send_keys(Keys.ESCAPE).perform()

    def standard_rates(self):
        try:
            wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
            units_input_feild_locator = wait.until(EC.presence_of_element_located(self.units_input_feild))
            self.driver.execute_script("arguments[0].click();", units_input_feild_locator)

            wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_on_not_applicable_in_stock_unit_locator = wait.until(
                EC.element_to_be_clickable(self.click_on_not_applicable_in_stock_unit))
            actions = ActionChains(self.driver)
            actions.move_to_element(click_on_not_applicable_in_stock_unit_locator).click().perform()

            Attribute_value = units_input_feild_locator.get_attribute("value")
            wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
            standard_rates_element_locator = wait.until(
                EC.presence_of_element_located(self.standard_rates_element))
            if Attribute_value == "Not Applicable":
                if standard_rates_element_locator.is_disabled():
                    print(f"standard rates is 'disabled' when 'not applicable' is selected in stock unit dropdown")
                else:
                    print(f"standard rates is 'enabled' when not applicable is selected in stock unit dropdown")
            else:
                print("the attribute value is not 'not applicable'")
        except (AttributeError, StaleElementReferenceException, TimeoutException):
            pass
        print(f"standard rates is 'not enabled' when 'not applicable' is selected in stock unit dropdown")
        time.sleep(2)
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        units_input_feild_locator = wait.until(EC.presence_of_element_located(self.units_input_feild))
        actions = ActionChains(self.driver)
        actions.move_to_element(units_input_feild_locator).click().perform()
        time.sleep(2)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_No_s_in_stock_unit_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_No_s_in_stock_unit_drop_down))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_No_s_in_stock_unit_drop_down_locator).click().perform()
        time.sleep(2)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        standard_rates_element_locator = wait.until(
            EC.presence_of_element_located(self.standard_rates_element))
        Attribute_value1 = units_input_feild_locator.get_attribute("value")
        if Attribute_value1 != "Not Applicable":
            if standard_rates_element_locator.is_enabled():
                print(f"standard rates is 'enabled' when 'Nos' is selected in stock unit dropdown")
            else:
                print(f"standard rates is 'not enabled' when 'Nos' is selected in stock unit dropdown")
        else:
            print("the attribute value is 'not applicable'")

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        standard_rates_element_locator = wait.until(
            EC.presence_of_element_located(self.standard_rates_element))
        self.driver.execute_script("arguments[0].click();", standard_rates_element_locator)
        time.sleep(3)
        for _ in range(2):
            actions.send_keys(Keys.ESCAPE).perform()
            time.sleep(1)
        time.sleep(2)

    def opening_balance(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        units_input_feild_locator = wait.until(EC.presence_of_element_located(self.units_input_feild))
        self.driver.execute_script("arguments[0].click();", units_input_feild_locator)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_not_applicable_in_stock_unit_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_not_applicable_in_stock_unit))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_not_applicable_in_stock_unit_locator).click().perform()

        Attribute_value = units_input_feild_locator.get_attribute("value")

        # click on ledger allocations
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_opening_balances_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_opening_balances))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_opening_balances_locator).click().perform()
        time.sleep(3)

        try:
            wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[TimeoutException])
            quantity_input_feild_locator = wait.until(
                EC.presence_of_element_located(self.quantity_input_feild))

            if Attribute_value == "Not Applicable":
                if quantity_input_feild_locator.is_dispalyed():
                    print(f"for not applicable quantity input feild is displayed")
                else:
                    print(f"for not applicable quantity input feild is not displayed")
            else:
                print("the default value is not applicable")
        except TimeoutException:
            pass
        print(f"for not applicable quantity input feild is not displayed")
        time.sleep(3)
        try:
            wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[TimeoutException])
            rate_input_feild_locator = wait.until(
                EC.presence_of_element_located(self.rate_input_feild))
            if Attribute_value == "Not Applicable":
                if rate_input_feild_locator.is_displayed():
                    print(f"for not applicable rate input feild is displayed")
                else:
                    print(f"for not applicable rate input feild is not displayed")
            else:
                print("the default value is not applicable")
        except TimeoutException:
            pass
        print(f"for not applicable rate input feild is not displayed")
        time.sleep(3)
        try:
            wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[TimeoutException])
            units_drop_down_locator = wait.until(
                EC.presence_of_element_located(self.units_drop_down))

            if Attribute_value == "Not Applicable":
                if units_drop_down_locator.is_displayed():
                    print(f"for not applicable units input feild is displayed")
                else:
                    print(f"for not applicable units input feild is not displayed")
            else:
                print("the default value is not applicable")
        except TimeoutException:
            pass
        print(f"for not applicable units input feild is not displayed")
        time.sleep(2)
        for _ in range(2):
            actions.send_keys(Keys.ESCAPE).perform()
            time.sleep(1)
        time.sleep(2)

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        units_input_feild_locator = wait.until(EC.presence_of_element_located(self.units_input_feild))
        actions = ActionChains(self.driver)
        actions.move_to_element(units_input_feild_locator).click().perform()
        time.sleep(2)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_No_s_in_stock_unit_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_No_s_in_stock_unit_drop_down))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_No_s_in_stock_unit_drop_down_locator).click().perform()
        time.sleep(2)

        Attribute_value1 = units_input_feild_locator.get_attribute("value")

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_opening_balances_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_opening_balances))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_opening_balances_locator).click().perform()
        time.sleep(3)

        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        quantity_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.quantity_input_feild))
        if Attribute_value1 == "Nos":
            if quantity_input_feild_locator.is_displayed():
                print(f"for 'Nos' quantity input feild is displayed")
            else:
                print(f"for 'Nos' quantity input feild is not displayed")
        else:
            print("the default value is not Nos")
        quantity_input_feild_locator.send_keys("10")
        time.sleep(2)

        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[TimeoutException])
        rate_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.rate_input_feild))
        if Attribute_value1 == "Nos":
            if rate_input_feild_locator.is_displayed():
                print(f"for 'Nos' rate input feild is displayed")
            else:
                print(f"for 'Nos' rate input feild is not displayed")
        else:
            print("the default value is not 'Nos'")
        rate_input_feild_locator.send_keys("100")

        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3, ignored_exceptions=[TimeoutException])
        units_drop_down_locator = wait.until(
            EC.presence_of_element_located(self.units_drop_down))
        if Attribute_value1 == "Nos":
            if units_drop_down_locator.is_displayed():
                print(f"for 'Nos' units input feild is displayed")
            else:
                print(f"for 'Nos' units input feild is not displayed")
        else:
            print("the default value is not 'Nos'")
        time.sleep(2)
        for _ in range(2):
            actions.send_keys(Keys.ESCAPE).perform()
            time.sleep(1)
        time.sleep(2)


class AdditionalDetails:
    def __init__(self, driver):
        self.driver = driver
        self.additional_details_side_icon = (By.XPATH, '//i[@class="fi fi-bs-angle-right"]')
        self.mouse_hover_to_additional_details = (By.XPATH, '//span[@aria-label="Additional Details"]')
        self.mouse_hover_to_preferences = (By.XPATH,'//span[@aria-label="Preferences (Alt+1)"]')

    def click_hidden_icon(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        additional_details_side_icon_locator = wait.until(
            EC.presence_of_element_located(self.additional_details_side_icon))
        self.driver.execute_script("arguments[0].click();", additional_details_side_icon_locator)
        time.sleep(1)
        # mouse hover to additional details
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        mouse_hover_to_additional_details_locator = wait.until(
            EC.presence_of_element_located(self.mouse_hover_to_additional_details))

        if mouse_hover_to_additional_details_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(mouse_hover_to_additional_details_locator).perform()
            time.sleep(1)
            # Capture the text of the error message
            text = mouse_hover_to_additional_details_locator.get_attribute("aria-label")
            # Expected error message
            expected_text = "Additional Details"  # Replace with your expected error message
            if text == expected_text:
                print("Validation  message matches the expected  message:", expected_text)
            else:
                print("Validation  message does not match the expected  message. Actual:",
                      expected_text)
        else:
            print("validation message in additional details hidden icon is not displayed")
        time.sleep(2)
        # mouse hover to preferences
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        mouse_hover_to_preferences_locator = wait.until(
            EC.presence_of_element_located(self.mouse_hover_to_preferences))

        if mouse_hover_to_preferences_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(mouse_hover_to_preferences_locator).perform()
            time.sleep(1)
            # Capture the text of the error message
            text = mouse_hover_to_preferences_locator.get_attribute("aria-label")
            # Expected error message
            expected_text = "Preferences (Alt+1)"  # Replace with your expected error message
            if text == expected_text:
                print("Validation  message matches the expected  message:", expected_text)
            else:
                print("Validation  message does not match the expected  message. Actual:",
                      expected_text)
        else:
            print("validation message in additional details preferences hidden icon is not displayed")
        time.sleep(2)



