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
        enter_password.send_keys("Mahesh@123")

    def click_login_button(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_login_button = wait.until(
            EC.element_to_be_clickable(self.login_button_locator))
        # Click_CreateButton_On_MainPage.click()
        self.driver.execute_script("arguments[0].click();", Click_login_button)


class CreateLedgerMasters:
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
        self.click_under_group_dropdown = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[1]')
        self.undergroup_dropdown_input_feild = (
            By.XPATH, '//input[@name="underGroup" and @placeholder="Select an option or create one"]')
        self.click_create_button_under_group_dropdown = (
            By.XPATH, '//button[@class="btn btn-secondary btn-sm btn-block overflow-elipsis b-r-3"]')
        # self.click_on_yes_in_redirected_group_page = (By.XPATH, '//button[normalize-space(text())="Yes"]')
        # self.select_sundry_creditors_group_in_undergroup_dropdown = (
        #     By.XPATH, '//div[normalize-space(text())="Sundry Creditors"]')
        self.select_sundry_creditors_group_in_undergroup_dropdown = (
            By.XPATH, '//div[normalize-space(text())="Sundry Debtors"]')
        self.check_default_value_in_registration_type = (
            By.XPATH, '//input[@name="regestrationType" and @placeholder="Registration Type"]')
        self.click_registration_type_drop_down = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[2]')
        self.click_on_regular_in_registration_type = (By.XPATH, '//div[normalize-space(text())="Regular"]')
        self.click_on_view_path = (By.XPATH, '//button[normalize-space(text())="View Path"]')
        self.toast_msg_display_for_empty_ledger_for_view_path_seeing = (
            By.XPATH, '//div[normalize-space(text())="Ledger name is required."]')
        self.check_ledger_name_in_view_path = (By.XPATH, '//button[@class="btn btn-primary btn-sm"]')
        self.group_in_view_path_page = (By.XPATH, '//p[@class="font-size-16 text-color-1 mb-0"]')
        self.primary_group_in_view_path = (By.XPATH, '(//p[@class="font-size-16 text-color-1 mb-0 text-center"])[2]')
        self.nature_of_group_in_view_path = (By.XPATH, '(//p[@class="font-size-16 text-color-1 mb-0 text-center"])[1]')
        self.close_button_of_view_path_page = (
            By.XPATH, '//button[@class="p-dialog-header-icon p-dialog-header-close p-link" and @aria-label="Close"]')
        self.registration_type_list = (By.XPATH, '//div[normalize-space(text())="Regular"]/ancestor::ul//li')
        self.GST_IN_input_feild = (By.XPATH, '//input[@name="gstin" and @placeholder="GSTIN" and @id="im1"]')
        self.active_symbol_for_correct_gst_in_no = (By.XPATH, '//i[@aria-label="Active"]')
        self.error_message_for_wrong_GST_IN_input = (By.XPATH, '//i[@aria-label="Not Found"]')
        self.click_view_details_page_for_correct_gst_in_no = (
            By.XPATH, '//button[normalize-space(text())="View Details"]')
        self.check_ledger_name_in_view_details_page = (By.XPATH, '//span[@class="text-primary"]')
        self.check_customer_name_in_view_details_page = (
            By.XPATH, '(//p[@class="font-size-14 mb-0 text-color-1 text-end overflow-elipsis"])[1]')
        self.check_full_screen_button_in_view_details = (
            By.XPATH, '//span[@class="p-dialog-header-maximize-icon pi pi-window-maximize"]')
        self.click_on_yes_while_closing_view_details_page_locator = (
            By.XPATH, '//button[normalize-space(text())="Yes"]')
        self.click_assessee_check_box = (By.XPATH, '(//div[@class="p-checkbox-box"])[1]')
        self.whether_transporter_check_box = (By.XPATH, '(//div[@class="p-checkbox-box"])[2]')
        self.transporter_id_input_feild = (By.XPATH, '//input[@name="transporterId" and @id="im4"]')
        self.pan_feild_in_tax_information = (By.XPATH, '//input[@name="pan"  and @id="im5"]')
        self.pan_feild_tag_for_matched_with_gstin = (
            By.XPATH, '//span[@class="pan-error pan-succes-label bg-success-label font-size-12 text-color-1"]')
        self.pan_feild_tag_for_not_matched_with_gstin = (
            By.XPATH, '//span[@class="pan-error pan-eror-label danger-label font-size-12 text-color-1"]')
        self.error_msg_for_after_crossing_10_digits = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 10 is reached."]')
        self.tan_input_feild = (By.XPATH, '//input[@name="tan"  and @id="im6"]')
        self.click_on_yes_in_redirected_group_page_element = (By.XPATH,'//button[@id="ACCEP"]')

    def click_and_select_organisation_drop_down(self):
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3,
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

    def Click_ledgers_button(self):
        try:
            wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3,
                                 ignored_exceptions=[Exception, TimeoutException])
            Click_on_ledgers = wait.until(
                EC.presence_of_element_located(self.click_on_ledgers_locator))
            Click_on_ledgers.click()
            return Click_on_ledgers
            # self.driver.execute_script("arguments[0].click();", Click_masters_in_create_ledger_locator)
        except (TimeoutException, ElementNotInteractableException, StaleElementReferenceException):
            pass

    def ledger_name_input_feild_placeholder(self):
        try:
            wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
            ledger_name_placeholder = wait.until(
                EC.presence_of_element_located(self.ledger_name_feild))
            placeholder = ledger_name_placeholder.get_attribute("placeholder")
            if placeholder is not None:
                print(f"the place holder is {placeholder}")
            else:
                print("the place holder not exists")
            return ledger_name_placeholder
        except StaleElementReferenceException:
            pass

    def ledger_name_input_feild_emptyfeild_error(self):
        try:
            actions = ActionChains(self.driver)
            actions.send_keys(Keys.TAB).perform()

            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        except (StaleElementReferenceException, TimeoutException, AttributeError, ElementClickInterceptedException):
            pass

    def special_alphanumeric(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        ledger_name_alphanumeric_special = wait.until(
            EC.presence_of_element_located(self.ledger_name_feild))
        return ledger_name_alphanumeric_special

    def special_characters_entry(self):
        self.special_alphanumeric().send_keys("dinesh@#$%%123")

    def duplicate_name_checking_in_ledger_name_input(self):
        try:
            wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
            ledger_name_duplication = wait.until(EC.presence_of_element_located(self.ledger_name_feild))
            attribute_value = ledger_name_duplication.get_attribute("value")

            # Clear the input field by simulating backspace key presses
            for _ in attribute_value:
                ledger_name_duplication.send_keys(Keys.BACKSPACE)
                time.sleep(0.1)

            ledger_name_duplication.send_keys("Fixed car")

            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        except TimeoutException:
            pass

    def enter_more_than_100_characters_in_ledger_name(self):
        value = self.ledger_name_input_feild_placeholder()
        attribute_value = value.get_attribute("value")

        # Clear the input field by simulating backspace key presses
        for _ in attribute_value:
            self.ledger_name_input_feild_placeholder().send_keys(Keys.BACKSPACE)
            time.sleep(0.1)
        text = "dinesh123" * 20
        value.send_keys(text)
        time.sleep(3)

    def error_msg_checking_for_ledger_input_feild_more_than_100_characters(self):
        # error message
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        time.sleep(4)

    def check_create_button_available_in_undergroup_drop_down(self):
        try:
            # enter something to display create button
            wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
            undergroup_dropdown_input_feild_locator = wait.until(
                EC.presence_of_element_located(self.undergroup_dropdown_input_feild))
            undergroup_dropdown_input_feild_locator.send_keys("pratice")
            return undergroup_dropdown_input_feild_locator
        except ElementClickInterceptedException:
            pass

    def click_create_button(self):
        # click create button
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        create_button_locator = wait.until(
            EC.presence_of_element_located(self.click_create_button_under_group_dropdown))
        actions = ActionChains(self.driver)
        # Hover over the button
        actions.move_to_element(create_button_locator).perform()
        create_button_locator.click()

    def again_click_create_button(self):
        try:
            time.sleep(3)
            Create_button = self.Click_CreateButton_On_MainPage().click()
            time.sleep(4)
            Masters_ledgers = self.Click_masters_in_create_ledger().click()
            time.sleep(4)
            return Create_button, Masters_ledgers
        except ElementClickInterceptedException:
            pass

    def again_click_on_ledgers(self):
        try:
            click_on_ledgers = self.Click_ledgers_button().click()
            return click_on_ledgers
        except (StaleElementReferenceException, TimeoutException):
            pass

    def click_on_yes_groups_page(self):
        try:
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            click_on_yes_in_redirected_group_page_element_locator = wait.until(
                EC.element_to_be_clickable(self.click_on_yes_in_redirected_group_page_element))
            actions = ActionChains(self.driver)
            actions.move_to_element(
                click_on_yes_in_redirected_group_page_element_locator).click().perform()
        except (ElementClickInterceptedException, TimeoutException):
            pass

    def click_on_yes(self):
        try:
            wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_on_yes_in_redirected_group_page_locator = wait.until(
                EC.element_to_be_clickable(self.click_on_yes_in_redirected_group_page))
            self.driver.execute_script("arguments[0].click();", click_on_yes_in_redirected_group_page_locator)
        except (TimeoutException, ElementClickInterceptedException):
            pass

    def select_under_group(self):
        time.sleep(3)
        value = self.special_alphanumeric()
        value.send_keys("dinesh")
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        select_under_group_drop_down_locator = wait.until(
            EC.presence_of_element_located(self.click_under_group_dropdown))
        self.driver.execute_script("arguments[0].click();", select_under_group_drop_down_locator)

    def select_sundry_creditors_in_under_group(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        select_sundry_creditors_group_in_undergroup_dropdown_locator = wait.until(
            EC.presence_of_element_located(self.select_sundry_creditors_group_in_undergroup_dropdown))
        self.driver.execute_script("arguments[0].click();",
                                   select_sundry_creditors_group_in_undergroup_dropdown_locator)
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.END).perform()
        time.sleep(2)
        value = self.ledger_name_input_feild_placeholder().get_attribute("value")
        for _ in value:
            self.ledger_name_input_feild_placeholder().send_keys(Keys.BACKSPACE)
            time.sleep(0.1)

    # view path
    def click_on_view_path_with_empty_ledger_name(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_view_path_locator = wait.until(
            EC.presence_of_element_located(self.click_on_view_path))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_view_path_locator).perform()
        self.driver.execute_script("arguments[0].click();", click_on_view_path_locator)
        # get toast message if ledger name is empty
        value = self.ledger_name_input_feild_placeholder()
        value1 = value.get_attribute("value")
        if value1 == " ":
            wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
            toast_msg_display_for_empty_ledger_for_view_path_seeing_locator = wait.until(
                EC.presence_of_element_located(self.toast_msg_display_for_empty_ledger_for_view_path_seeing))
            if toast_msg_display_for_empty_ledger_for_view_path_seeing_locator.is_displayed:
                application_msg = toast_msg_display_for_empty_ledger_for_view_path_seeing_locator.text
                Expected_msg = "Ledger name is required"
                if application_msg == Expected_msg:
                    print("application msg and Expected msg both are equal")
                else:
                    print("application msg and Expected msg both are not equal")
            else:
                print("toast  msg is not displayed")
        else:
            print("Ledger name is not empty")
        return click_on_view_path_locator

    def click_view_path_with_ledger_name(self):
        self.ledger_name_input_feild_placeholder().send_keys("dinesh")

    def click_view_path_with_ledger_name1(self):
        try:
            value1 = self.ledger_name_input_feild_placeholder().get_attribute("value")
            value2 = self.check_create_button_available_in_undergroup_drop_down().get_attribute("value")
            print(value2)
            wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_on_view_path_locator = wait.until(
                EC.visibility_of_element_located(self.click_on_view_path))
            self.driver.execute_script("arguments[0].click();", click_on_view_path_locator)

            wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3,
                                 ignored_exceptions=[Exception, TimeoutException])
            click_on_view_path_locator = wait.until(
                EC.presence_of_element_located(self.check_ledger_name_in_view_path))
            text = click_on_view_path_locator.text
            print(text)
            if text == value1:
                print("ledger name and ledgername in view path are same")
            else:
                print("ledger name and ledgername in view path are not same")
            # group in view path
            wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3,
                                 ignored_exceptions=[Exception, TimeoutException])
            group_in_view_path_page_locator = wait.until(
                EC.presence_of_element_located(self.group_in_view_path_page))
            text1 = group_in_view_path_page_locator.text
            if text1 == value2:
                print("under group and group in view path are same")
            else:
                print("under group and group in view path are not same")
        except ElementClickInterceptedException:
            pass

    def primary_group_Nature_of_group_in_view_path(self):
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

        # Nature of group in view path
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

        # # to close view path with esc and close button
        # actions = ActionChains(self.driver)
        # actions.send_keys(Keys.ESCAPE).perform()
        # time.sleep(3)
        # wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        # click_on_view_path_locator = wait.until(
        #     EC.visibility_of_element_located(self.click_on_view_path))
        # self.driver.execute_script("arguments[0].click();", click_on_view_path_locator)

        # X-close button
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        close_button_of_view_path_page_locator = wait.until(
            EC.visibility_of_element_located(self.close_button_of_view_path_page))
        self.driver.execute_script("arguments[0].click();", close_button_of_view_path_page_locator)

    def check_default_value_in_registration_type_locator(self):
        # check default value
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        check_default_value_in_registration_type_locator = wait.until(
            EC.presence_of_element_located(self.check_default_value_in_registration_type))
        value = check_default_value_in_registration_type_locator.get_attribute("value")
        print(value)

        # close under group dropdown
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(8)

    def open_registration_type_dropdown_and_check_list_with_frd(self):
        try:
            wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_registration_type_drop_down_locator = wait.until(
                EC.element_to_be_clickable(self.click_registration_type_drop_down))
            self.driver.execute_script("arguments[0].click();", click_registration_type_drop_down_locator)
            # check list
            frd_list = ["Unknown", "Regular", "Composition", "Unregistered/Consumer", "Government entity/ TDS",
                        "Regular - SEZ", "Regular - Deemed Exporter", "Regular - Exports (EOU)",
                        "Regular - E-Commerce Operator", "Input Service Distributor", "Embassy/UN Body.",
                        "Non-Resident Taxpayer"]
            # registration type list locator
            wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_registration_type_dropdown_list_locator = wait.until(
                EC.presence_of_all_elements_located(self.registration_type_list))
            for element in click_registration_type_dropdown_list_locator:
                element_text = element.text
                if any(item in element_text for item in frd_list):
                    print(f"registration type elements and frd list are equal,{element_text}")
                else:
                    print(f"registration type elements and frd list are not equal,{element_text}")
        except (ElementClickInterceptedException, TimeoutException):
            pass

    def click_on_regular_in_registration_type_dropdown(self):
        # click regular in registration type dropdown
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_regular_in_registration_type_locator = wait.until(
            EC.presence_of_element_located(self.click_on_regular_in_registration_type))
        self.driver.execute_script("arguments[0].click();", click_on_regular_in_registration_type_locator)
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

    def GST_IN_input_feild_element(self):
        # correct GST-IN input
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        GST_IN_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild))
        return GST_IN_input_feild_locator

    def send_gst_no_in_gst_feild(self):
        self.GST_IN_input_feild_element().send_keys("37AEDFS4055E1Z3")

    def click_active_symbol_and_view_details(self):
        # Active symbol
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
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
            print("validation message in empty Ledger input feild is not displayed")

        active_symbol_for_correct_gst_in_locator.click()

    def check_view_details_for_correct_gst_in_input_feild(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_view_details_page_for_correct_gst_in_no_locator = wait.until(
            EC.presence_of_element_located(self.click_view_details_page_for_correct_gst_in_no))
        click_view_details_page_for_correct_gst_in_no_locator.click()

        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        check_ledger_name_in_view_details_page_locator = wait.until(
            EC.presence_of_element_located(self.check_ledger_name_in_view_details_page))
        input1 = self.ledger_name_input_feild_placeholder().get_attribute("value")
        text = check_ledger_name_in_view_details_page_locator.text
        if input1 == text:
            print("Both ledgername and customer name in view details are same")
        else:
            print("Both ledgername and customer name in view details are not same")

        # check customer name in view details_page
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        check_customer_name_in_view_details_page_locator = wait.until(
            EC.presence_of_element_located(self.check_customer_name_in_view_details_page))
        text = check_customer_name_in_view_details_page_locator.text
        Expected_text = "SRI LALITHA JEWELLERS"
        if text == Expected_text:
            print("customer name text in application in Expected text are same")
        else:
            print("customer name text in application in Expected text are not same")
        time.sleep(5)

    def check_full_screen_and_close_in_view_details(self):
        try:
            wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
            check_full_screen_button_in_view_details_locator = wait.until(
                EC.element_to_be_clickable(self.check_full_screen_button_in_view_details))
            self.driver.execute_script("arguments[0].click();", check_full_screen_button_in_view_details_locator)
            time.sleep(2)
            self.driver.execute_script("arguments[0].click();", check_full_screen_button_in_view_details_locator)

            # click escape button to close
            actions = ActionChains(self.driver)
            actions.send_keys(Keys.ESCAPE).perform()

        except (ElementClickInterceptedException, ElementNotInteractableException):
            pass

    def click_on_yes_while_closing_view_details_page(self):
        try:
            switchingToPopUpWindow = self.driver.window_handles[-1]
            self.driver.switch_to.window(switchingToPopUpWindow)

            wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_on_yes_while_closing_view_details_page1 = wait.until(
                EC.element_to_be_clickable(self.click_on_yes_while_closing_view_details_page_locator))
            click_on_yes_while_closing_view_details_page1.click()
        except (TimeoutException, ElementNotInteractableException):
            pass

    def click_on_close_button_in_view_details(self):
        try:
            time.sleep(3)
            actions = ActionChains(self.driver)
            actions.send_keys(Keys.ESCAPE).perform()
            time.sleep(3)
            actions = ActionChains(self.driver)
            actions.send_keys(Keys.ESCAPE).perform()
        except ElementNotInteractableException:
            pass

    def check_wrong_GST_In_input_feild(self):
        GST_IN_input_field = self.GST_IN_input_feild_element()
        attribute_value = GST_IN_input_field.get_attribute("value")
        # Clear the input field by simulating backspace key presses
        for _ in attribute_value:
            GST_IN_input_field.send_keys(Keys.BACKSPACE)
            time.sleep(0.1)

        # Enter the new value into the input field
        GST_IN_input_field.send_keys("37AEDFS4055E1Z4")
        time.sleep(2)
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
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

    def whether_assessee_of_other_territory_check_box(self):
        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_assessee_check_box_locator = wait.until(
            EC.element_to_be_clickable(self.click_assessee_check_box))
        time.sleep(2)
        self.driver.execute_script("arguments[0].click();", click_assessee_check_box_locator)
        time.sleep(2)
        self.driver.execute_script("arguments[0].click();", click_assessee_check_box_locator)
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()

    def whether_transporter_check_box_element(self):
        # whether transporter
        try:
            wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
            whether_transporter_check_box_locator = wait.until(
                EC.element_to_be_clickable(self.whether_transporter_check_box))
            self.driver.execute_script("arguments[0].click();", whether_transporter_check_box_locator)
            # self.driver.execute_script("arguments[0].click();", whether_transporter_check_box_locator)
            time.sleep(3)
            actions = ActionChains(self.driver)
            actions.send_keys(Keys.ESCAPE).perform()
            time.sleep(7)
            transporter_id_input_feild_locator = None
            if whether_transporter_check_box_locator.is_selected():
                wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
                transporter_id_input_feild_locator = wait.until(
                    EC.presence_of_element_located(self.transporter_id_input_feild))
                if transporter_id_input_feild_locator.is_displayed():
                    print("transporter-id is displayed after checking check-box of whether transporter")
                else:
                    print("transporter-id is not displayed after checking check-box of whether transporter")
            else:
                print("whether transporter element is not selected")
            time.sleep(5)
            Gst_in_attribute_value = self.GST_IN_input_feild_element().get_attribute("value")
            time.sleep(5)
            transporter_id_attribute_value = transporter_id_input_feild_locator.get_attribute("value")
            if Gst_in_attribute_value == transporter_id_attribute_value:
                print(
                    f"Gst_in_attribute_value:{Gst_in_attribute_value} and transporter_id_attribute_value:{transporter_id_attribute_value} are equal")
            else:
                print(
                    f"Gst_in_attribute_value:{Gst_in_attribute_value} and transporter_id_attribute_value:{transporter_id_attribute_value} are not equal")

        except (TimeoutException, AttributeError):
            pass

    def Pan_no_in_Tax_information(self):
        Gst_in_attribute_value = self.GST_IN_input_feild_element().get_attribute("value")
        sliced_first_input_value = Gst_in_attribute_value[2:13]

        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        pan_feild_in_tax_information_locator = wait.until(
            EC.presence_of_element_located(self.pan_feild_in_tax_information))
        pan_feild_attribute_value = pan_feild_in_tax_information_locator.get_attribute("value")
        if sliced_first_input_value == pan_feild_attribute_value:
            print("pan feild and 'pan in gst' are equal")

        else:
            print("pan feild and 'pan in gst' are not equal")
        return pan_feild_in_tax_information_locator

    def check_tag_in_pan_feild(self):
        # check tag displayed "PAN matched with GSTIN
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        pan_feild_tag_for_matched_with_gstin_locator = wait.until(
            EC.presence_of_element_located(self.pan_feild_tag_for_matched_with_gstin))
        text1 = pan_feild_tag_for_matched_with_gstin_locator.text
        Expected_value = "PAN matched with GSTIN."
        if text1 == Expected_value:
            print("tag 'pan matched with gstin ' is displayed and matched")
        else:
            print("tag 'pan matched with gstin ' is displayed and not matched")
        # check tag displayed "PAN does not matched with GSTIN"
        self.Pan_no_in_Tax_information().send_keys("EWS")
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        pan_feild_tag_for_not_matched_with_gstin_locator = wait.until(
            EC.presence_of_element_located(self.pan_feild_tag_for_not_matched_with_gstin))
        text2 = pan_feild_tag_for_not_matched_with_gstin_locator.text
        Expected_value = "PAN does not match with GSTIN."
        if text2 == Expected_value:
            print("tag 'pan does not match with gstin ' is displayed and matched")
        else:
            print("tag 'pan does not match with gstin ' is displayed and not matched")

    def pan_feild_crossing_10_digits(self):
        self.Pan_no_in_Tax_information().send_keys("EWS")
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
            print("validation message in pan feild after crossing 10 characters is not displayed")

    def TAN_feild_element(self):
        # clear tan error
        value = self.Pan_no_in_Tax_information()
        attribute_value = value.get_attribute("value")

        # Clear the input field by simulating backspace key presses
        for _ in attribute_value:
            value.send_keys(Keys.BACKSPACE)
            time.sleep(0.1)
        value.send_keys("AEDFS4055E")

        # check correct format of tan
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        tan_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.tan_input_feild))
        tan_input_feild_locator.send_keys("PDES03028F")

        # check error message more than 10 characters
        time.sleep(3)
        tan_input_feild_locator.send_keys("SQL")
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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


class AdditionalDetails:
    def __init__(self, driver):
        self.driver = driver
        self.additional_details_side_icon = (By.XPATH, '//i[@class="fi fi-bs-angle-right"]')
        self.when_icon_in_hidden_stage_check_preferences = (
            By.XPATH, '//div[@class="d-flex justify-content-between icn-center-position"]')
        self.reclick_hidden_icon_button_locator = (By.XPATH, '//i[@class="fi fi-bs-angle-left"]')
        self.click_on_preferences = (By.XPATH, '//span[normalize-space(text())="Preferences"]')
        self.alias_check_box_click = (
            By.XPATH, '(//label[normalize-space(text())="Provide Alias"]//parent::div//child::div)[3]')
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
        self.click_price_list_drop_down = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.list_in_price_list = (By.XPATH, '//div[normalize-space(text())="Not Applicable"]//ancestor::ul//li//div')
        self.click_on_price_level_2_in_price_list = (By.XPATH, '//div[normalize-space(text())="Price Level-2"]')
        self.close_preferences_tab = (By.XPATH, '//button[@class="p-dialog-header-icon p-dialog-header-close p-link"]')

    def additional_details_side_icon_element(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        additional_details_side_icon_locator = wait.until(
            EC.presence_of_element_located(self.additional_details_side_icon))
        self.driver.execute_script("arguments[0].click();", additional_details_side_icon_locator)
        return additional_details_side_icon_locator

    def when_icon_in_hidden_stage_check_preferences_element(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

    def reclick_hidden_icon_button(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        reclick_hidden_icon_button_element = wait.until(
            EC.presence_of_element_located(self.reclick_hidden_icon_button_locator))
        self.driver.execute_script("arguments[0].click();", reclick_hidden_icon_button_element)

    def click_preferences_tab_with_Alt_and_preferences_button(self):
        # actions = ActionChains(self.driver)
        # # Perform ALT + P keyboard shortcut
        # actions.key_down(Keys.ALT).send_keys('p').key_up(Keys.ALT).perform()
        # time.sleep(3)
        # # actions = ActionChains(self.driver)
        # # actions.send_keys(Keys.ESCAPE).perform()
        # # # click on preferences
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_preferences_locator = wait.until(
            EC.presence_of_element_located(self.click_on_preferences))
        self.driver.execute_script("arguments[0].click();", click_on_preferences_locator)
        time.sleep(5)
        return click_on_preferences_locator

    def click_alias_check_box_in_feilds_tab_in_preferences(self):
        try:
            wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
            alias_check_box_click_locator = wait.until(
                EC.element_to_be_clickable(self.alias_check_box_click))
            time.sleep(3)
            actions = ActionChains(self.driver)
            # Hover over the element
            actions.move_to_element(alias_check_box_click_locator).perform()
            self.driver.execute_script("arguments[0].click();", alias_check_box_click_locator)
            time.sleep(5)
        except TimeoutException:
            pass

    def description_check_box_click(self):
        try:
            wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
            description_check_box_click_element_locator = wait.until(
                EC.element_to_be_clickable(self.description_check_box_click_element))
            time.sleep(3)
            actions = ActionChains(self.driver)
            # Hover over the element
            actions.move_to_element(description_check_box_click_element_locator).perform()
            self.driver.execute_script("arguments[0].click();", description_check_box_click_element_locator)
            time.sleep(3)
        except TimeoutException:
            pass

    def iec_check_box_click(self):
        try:
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
            iec_code_check_box_locator = wait.until(
                EC.element_to_be_clickable(self.iec_code_check_box))
            time.sleep(3)
            actions = ActionChains(self.driver)
            # Hover over the element
            actions.move_to_element(iec_code_check_box_locator).perform()
            self.driver.execute_script("arguments[0].click();", iec_code_check_box_locator)
            time.sleep(3)
        except TimeoutException:
            pass

    def alias_text_in_feilds_in_preferences(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        alias_text_locator = wait.until(
            EC.presence_of_element_located(self.alias_text))
        alias_text_locator_text = alias_text_locator.text
        Expected_text = "It is a short name for the ledger. This determines whether to ask the user for “Alias” or not."
        if alias_text_locator_text == Expected_text:
            print("alias text is equal to expected text")
        else:
            print("alias text is not equal to expected text")

    def provide_description_text_in_feilds_preferences(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        description_text_in_feilds_locator = wait.until(
            EC.presence_of_element_located(self.description_text_in_feilds))
        description_text = description_text_in_feilds_locator.text
        Expected_text = "Ledger description is the additional comments that a user wants to provide for “Ledger”. Upto 200 character may required."
        if description_text == Expected_text:
            print("description text is equal to expected text")
        else:
            print("description text is not equal to expected text")

    def provide_IEC_code_text_element(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        provide_IEC_code_text_locator = wait.until(
            EC.presence_of_element_located(self.provide_IEC_code_text))
        IEC_code_text = provide_IEC_code_text_locator.text
        Expected_text = "Enable this option to provide import Export Code of the Customer/Supplier"
        if IEC_code_text == Expected_text:
            print("IEC code text is equal to expected text")
        else:
            print("IEC code text is not equal to expected text")

    def click_on_features(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_features_in_preferences_locator = wait.until(
            EC.presence_of_element_located(self.click_on_features_in_preferences))
        self.driver.execute_script("arguments[0].click();", click_on_features_in_preferences_locator)
        return click_on_features_in_preferences_locator

    def default_credit_period_input_feild(self):
        try:
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
            default_credit_period_locator = wait.until(
                EC.presence_of_element_located(self.default_credit_period))
            if default_credit_period_locator.is_enabled():
                print("before clicking maintain bill by bill check box,it is enabled state")
            else:
                print("before clicking maintain bill by bill check box,it is disabled state")
        except AttributeError:
            pass

    def click_maintain_bill_bill_check_box(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_maintain_bill_bill_locator = wait.until(
            EC.presence_of_element_located(self.click_on_maintain_bill_bill))
        self.driver.execute_script("arguments[0].click();", click_on_maintain_bill_bill_locator)

    def maintain_bill_bill_text(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        maintain_bill_bill_text_element_locator = wait.until(
            EC.presence_of_element_located(self.maintain_bill_bill_text_element))
        maintain_bill_bill_text = maintain_bill_bill_text_element_locator.text
        Expected_text = '''If "Bill by Bill" is enabled, they will be activated in 'Vouchers' whenever this ledger is used.'''
        if maintain_bill_bill_text == Expected_text:
            print("maintain bill by bill text is equal to expected text")
        else:
            print("maintain bill by bill text is not equal to expected text")

    def check_default_credit_period_input_feild_disable_after_selecting_maintain_bill_bill_check_box(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        default_credit_period_locator = wait.until(
            EC.presence_of_element_located(self.default_credit_period))
        if default_credit_period_locator.is_enabled():
            print("after clicking maintain bill by bill check box,it is enabled state")
            # only numeric
            default_credit_period_locator.send_keys("1233444")
            # show error when enter decimals
            default_credit_period_locator.send_keys(.11)
            # error message
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        else:
            print("after clicking maintain bill by bill check box,it is disabled state")
        # reset value to clear error
        attribute_value = default_credit_period_locator.get_attribute("value")

        # Clear the input field by simulating backspace key presses
        time.sleep(2)
        for _ in attribute_value:
            default_credit_period_locator.send_keys(Keys.BACKSPACE)
            time.sleep(0.1)
        time.sleep(2)
        default_credit_period_locator.send_keys(100)

    def default_credit_limit_before_uncheck_maintain_bill_bill(self):
        try:
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
            default_credit_limit_input_feild_locator = wait.until(
                EC.presence_of_element_located(self.default_credit_limit_input_feild))
            if default_credit_limit_input_feild_locator.is_enabled():
                print("before clicking maintain bill by bill check box,it is enabled state")
            else:
                print("before clicking maintain bill by bill check box,it is disabled state")
        except AttributeError:
            pass

    def default_credit_limit_after_uncheck_maintain_bill_bill(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        default_credit_limit_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.default_credit_limit_input_feild))
        if default_credit_limit_input_feild_locator.is_enabled():
            print("after clicking maintain bill by bill check box,it is enabled state")
            # only numeric
            default_credit_limit_input_feild_locator.send_keys("1233444.56")
            # show error when enter decimals
            default_credit_limit_input_feild_locator.send_keys(.11)
            # used action chains TAB button to display error
            time.sleep(2)
            actions = ActionChains(self.driver)
            actions.send_keys(Keys.TAB).perform()
            # error message
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        else:
            print("after clicking maintain bill by bill check box,it is disabled state")
        # reset value
        attribute_value = default_credit_limit_input_feild_locator.get_attribute("value")

        # Clear the input field by simulating backspace key presses
        time.sleep(2)
        for _ in attribute_value:
            default_credit_limit_input_feild_locator.send_keys(Keys.BACKSPACE)
            time.sleep(0.1)
        time.sleep(2)
        default_credit_limit_input_feild_locator.send_keys(100.23)

    def click_enable_cost_center_check_box_and_text(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_enable_cost_center_check_box_element_locator = wait.until(
            EC.presence_of_element_located(self.click_enable_cost_center_check_box_element))
        self.driver.execute_script("arguments[0].click();", click_enable_cost_center_check_box_element_locator)
        # enable cost center text
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        enable_cost_center_text_locator = wait.until(
            EC.presence_of_element_located(self.enable_cost_center_text))
        Enable_cost_center_text = enable_cost_center_text_locator.text
        Expected_text = '''If "Bill by Bill" is enabled, they will be activated in 'Vouchers' whenever this ledger is used.'''
        if Enable_cost_center_text == Expected_text:
            print("Enable cost center text is equal to expected text")
        else:
            print("Enable cost center text is not equal to expected text")

    def enable_intrest_calculation_check_box_and_text(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        enable_intrest_calculation_element = wait.until(
            EC.presence_of_element_located(self.enable_intrest_calculation))
        self.driver.execute_script("arguments[0].click();", enable_intrest_calculation_element)
        # enable cost center text
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        enable_intrest_calculation_text_locator = wait.until(
            EC.presence_of_element_located(self.enable_intrest_calculation_text))
        Enable_Intrest_calculation_text = enable_intrest_calculation_text_locator.text
        Expected_text = '''If "Bill by Bill" is enabled, they will be activated in 'Vouchers' whenever this ledger is used.'''
        if Enable_Intrest_calculation_text == Expected_text:
            print("Enable intrest calculation text is equal to expected text")
        else:
            print("Enable intrest calculation text is not equal to expected text")

    def price_list_default_value(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        price_list_input_feild_to_check_default_value_locator = wait.until(
            EC.presence_of_element_located(self.price_list_input_feild_to_check_default_value))
        attribute_value = price_list_input_feild_to_check_default_value_locator.get_attribute("value")
        Expected_value = "Not Applicable"
        if attribute_value == Expected_value:
            print("default value in price list and expected value are same")
        else:
            print("default value in price list and expected value are not  same")

    def pricelist_dropdown_click(self):
        try:
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
            click_price_list_drop_down_locator = wait.until(
                EC.element_to_be_clickable(self.click_price_list_drop_down))
            self.driver.execute_script("arguments[0].click();", click_price_list_drop_down_locator)
        except StaleElementReferenceException:
            pass

    def print_list_in_price_list(self):
        try:
            # print list and select 1 element on list
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
            list_in_price_list_locator = wait.until(
                EC.presence_of_all_elements_located(self.list_in_price_list))
            for element in list_in_price_list_locator:
                print(element.text)
                time.sleep(2)
            # click on price-level-2
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
            click_on_price_level_2_in_price_list_locator = wait.until(
                EC.presence_of_element_located(self.click_on_price_level_2_in_price_list))
            click_on_price_level_2_in_price_list_locator.click()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            pass

    def close_preferences_tab_element(self):
        # list
        # to close page
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        close_preferences_tab_locator = wait.until(
            EC.presence_of_element_located(self.close_preferences_tab))
        self.driver.execute_script("arguments[0].click();", close_preferences_tab_locator)


class additional_details_tax_applicability:
    def __init__(self, driver):
        self.driver = driver
        self.click_on_Tax_applicability_button_in_additional_details = (
            By.XPATH, '//span[normalize-space(text())="Tax Applicability"]')
        self.pan_input_feild_in_tds_in_tax_applicability = (By.XPATH, '//input[@name="panNum" and @id="td2"]')
        self.error_message_in_pan_input_feild = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 10 is reached."]')
        self.close_tax_applicability_feild_to_check_pan_no_button = (
            By.XPATH, '//button[@class="p-dialog-header-icon p-dialog-header-close p-link"]')
        self.residential_status_input_feild = (By.XPATH, '//input[@id="td03" and @name="residentialStatus"]')
        self.resendential_status_drop_down = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.resendential_status_list = (By.XPATH, '//div[normalize-space(text())="Resident"]//ancestor::ul//li/div')
        self.click_on_resident_in_resident_drop_down = (By.XPATH, '//div[normalize-space(text())="Resident"]')
        self.click_type_of_deductee_dropdown_click_locator = (
            By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[4]')
        self.list_in_type_of_deductee_drop_down_when_resident_is_selected_in_resendential_status_drop_down = (
            By.XPATH, '//div[normalize-space(text())="Artificial Judicial Person"]//ancestor::ul//li//div')
        self.click_on_non_resident_in_resential_status_drop_down = (
            By.XPATH, '//div[normalize-space(text())="Non Resident"]')
        self.list_in_type_of_deductee_drop_down_when_non_resident_is_selected_in_resendential_status_drop_down = (
            By.XPATH, '//div[normalize-space(text())="Individual/HUF"]//ancestor::ul//li/div')
        self.Tds_deduction_preference_tool_tip_element = (
            By.XPATH, '//i[@class="fi fi-br-info font-size-12 v-h-0 v-align-middle"]')
        self.tds_deduction_preference_input = (By.XPATH, '//input[@id="td05" and @name="tdsDeductionPreference"]')
        self.ignore_tds_threshold_limit = (By.XPATH, '(//label[normalize-space(text())="Ignore TDS Threshold limit"]'
                                                     '//parent::div//child::div)[3]')
        self.lower_deduction_details_hidden_icon_click = (By.XPATH,
                                                          '//p[@class="font-size-14 mb-0"]')
        self.nature_of_payment_drop_down_click_locator = (
            By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[6]')
        self.nature_of_payment_list = (
            By.XPATH, '//div[normalize-space(text())="Insurance Commission"]//ancestor::ul//li//div')
        self.click_on_kitaab_image = (
            By.XPATH,
            '//img[@class="c-sidebar-brand-full mobile-logo-width img-fluid inside-logo-full normal-theme-logo"]')
        self.click_on_TDS_nature_of_payment_in_kitaab = (
            By.XPATH, '//div[normalize-space(text())="TDS Nature of Payment"]')
        self.check_tds_nature_of_payment_in_kitaab_image_lists = (
            By.XPATH, '//p[normalize-space(text())="Commission Or Brokerage"]//ancestor::tbody//tr/td[1]')
        self.click_on_tcs = (By.XPATH, '//button[normalize-space(text())="TCS"]')
        self.click_on_tcs_toggle = (By.XPATH, '//span[@class="p-inputswitch-slider"]')
        self.pan_input_feild_locator = (By.XPATH, '//input[@name="panNum" and @id="tc2"]')
        self.close_button_in_tcs = (
            By.XPATH, '//button[@class="p-dialog-header-icon p-dialog-header-close p-link" and @aria-label="Close"]')
        self.error_message_of_pan_feild_in_tcs_crossing_10_digits = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 10 is reached."]')
        self.click_on_resendential_status_drop_down_in_tcs = (
            By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.resendential_dropdown_list_in_tcs = (
            By.XPATH, '//div[normalize-space(text())="Resident"]//ancestor::ul//child::div')
        self.click_on_resident_in_resendential_status_in_tcs = (By.XPATH, '//div[normalize-space(text())="Resident"]')
        self.click_on_type_of_collectee_dropdown = (
            By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[4]')
        self.resendential_status_input_feild_in_tcs = (By.XPATH, '//input[@name="residentialStatus" and @id="tc3"]')
        self.type_of_collectee_drop_down_in_tcs_for_resident = (
            By.XPATH, '//div[normalize-space(text())="Artificial Judicial Person"]//ancestor::ul/li/div')

        self.click_on_non_resident_in_resendential_status_in_tcs = (
            By.XPATH, '//div[normalize-space(text())="Non Resident"]')
        self.type_of_collectee_dropdown_list_for_non_resident = (
            By.XPATH, '//div[normalize-space(text())="Artificial Judicial Person"]//ancestor::ul/child::li/child::div')
        self.click_tcs_collection_preference_dropdown_click = (By.XPATH,
                                                               '(//button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[4]')
        self.TCS_collection_preference_list_elements = (
            By.XPATH, '//div[normalize-space(text())="With PAN"]//ancestor::ul//child::li/child::div')
        self.click_on_with_pan_in_tcs_collection_preference_in_tcs = (
            By.XPATH, '//div[normalize-space(text())="With PAN"]')
        self.click_on_lower_deduction_details_in_tcs = (
            By.XPATH,
            '//p[normalize-space(text())="Lower Rate of Collection"]//parent::div//following-sibling::div//child::i')
        self.click_on_Ignore_threshold_limit_check_box_in_tcs_element = (
            By.XPATH, '(//label[normalize-space(text())="Ignore TCS Threshold limit"]//parent::div//child::div[1])[1]')
        self.click_on_nature_of_goods_dropdown_click_in_tcs = (By.XPATH,
                                                               '//input[@placeholder="Select Nature of Goods"]//parent::div//following-sibling::div//button')
        self.select_an_element_in_parking_lot_in_nature_of_goods = (
            By.XPATH, '//div[normalize-space(text())="Parking Lot"]')
        self.input_feild_of_nature_of_goods_in_lower_deduction_details_in_tcs = (By.XPATH,
                                                                                 '//input[@id="tcr10" and @name="ledgerTcsLowerInfo[0].organizationTcsNatureOfGoodId" and @placeholder="Select Nature of Goods"]')
        self.nature_of_goods_list_in_create_ledger_in_tcs = (By.XPATH,
                                                             '//div[normalize-space(text())="Providing of Any Services (Other Than Ch-XVII-B)"]//ancestor::ul//li//div')
        self.click_on_tax_applicability_close_button = (By.XPATH,
                                                        '//p[normalize-space(text())="Tax Applicability"]//parent::div//parent::div//following-sibling::div//child::button')
        self.click_on_kitaab_image_to_check_nature_of_goods = (
            By.XPATH,
            '//img[@class="c-sidebar-brand-full mobile-logo-width img-fluid inside-logo-full normal-theme-logo"]')
        self.click_on_provision_drop_down_in_tcs = (By.XPATH,
                                                    '(//button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[7]')
        self.provision_list_in_tcs = (By.XPATH, '//div[normalize-space(text())="206C"]//ancestor::ul//child::li//div')
        self.click_on_provision_element_206_in_tcs = (By.XPATH, '//div[normalize-space(text())="206C"]')
        self.certificate_details_input_feild_in_tcs = (
            By.XPATH, '//input[@placeholder="Certificate Details"  and @id="tcr30"]')
        self.error_message_for_after_crossing_20 = (
            By.XPATH, '//i[@aria-label="The Maximum Character Limit of 20 is reached."]')
        self.error_msg_in_for_empty_input_in_applicable_from_in_tcs = (
            By.XPATH, '//i[@aria-label="Applicable FFrom Date is mandatory."]')
        self.applicable_from_date_in_lower_deduction_details_locator_in_tcs = (
            By.XPATH,
            '//input[@placeholder="DD/MM/YYYY" and @name="ledgerTcsLowerInfo[0].applicableFrom" and @id="tcr40"]')
        self.error_msg_for_invalid_date_format_in_applicable_From_in_tcs = (By.XPATH, '//i[@aria-label="Invalid Date"]')
        self.error_msg_for_before_begging_date_in_applicable_from_date = (
            By.XPATH, '//i[@aria-label="Applicable From Date cannot be prior to Books Beginning From Date."]')
        self.applicable_to_input_feild_in_tcs = (
            By.XPATH, '//input[@name="ledgerTcsLowerInfo[0].applicableTo"  and @id="tcr50"]')
        self.error_message_for_empty_input_applicable_to_date_in_tcs = (
            By.XPATH, '//i[@aria-label="Applicable To Date is mandatory."]')
        self.error_message_for_improper_date_format_of_applicable_to_in_tcs = (
            By.XPATH, '//i[@aria-label="Invalid Date"]')
        self.error_message_for_applicable_to_date_before_to_applicable_from_date = (
            By.XPATH, '//i[@aria-label="To Date cannot be prior to Applicable From."]')
        self.tcs_input_feild_in_tcs = (
            By.XPATH, '//input[@name="ledgerTcsLowerInfo[0].tcs" and @id="tcr60" and @placeholder="%"]')
        self.error_message_of_more_than_100_value_in_tcs = (
            By.XPATH, '//i[@aria-label="Please enter between 0 to 100 %."]')
        self.error_message_for_value_with_only_decimals_like_dot_in_tcs = (
            By.XPATH, '//i[@aria-label="Please enter only numreic values."]')
        self.error_message_in_tcs_more_than_4_decimals_in_tcs = (
            By.XPATH, '//i[@aria-label="Decimals only allowed upto four places."]')
        self.click_on_add_record_in_lower_deduction_details_in_tcs_element = (
            By.XPATH, '//button[@class="btn btn-link text-primary btn-sm"]')
        self.click_on_delete_button_in_lower_deduction_details_in_tcs_element = (
            By.XPATH, '//button[@class="btn btn-link text-danger btn-sm"]')
        self.click_on_msme = (By.XPATH, '//button[normalize-space(text())="MSME"]')
        self.default_value_in_registration_type_drop_down_in_msme_in_tcs_element = (
            By.XPATH, '//input[@placeholder="Select" and @name="type" and @id="m1"]')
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

    def click_on_tax_applicability(self):
        try:
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
            click_on_Tax_applicability_button_in_additional_details_locator = wait.until(
                EC.element_to_be_clickable(self.click_on_Tax_applicability_button_in_additional_details))
            self.driver.execute_script("arguments[0].click();",
                                       click_on_Tax_applicability_button_in_additional_details_locator)
            time.sleep(5)
            return click_on_Tax_applicability_button_in_additional_details_locator
        except ElementClickInterceptedException:
            pass

    def click_on_space_bar_to_enable_tds(self):
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.SPACE).perform()

    def pan_input_feild(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        pan_input_feild_in_tds_in_tax_applicability_locator = wait.until(
            EC.presence_of_element_located(self.pan_input_feild_in_tds_in_tax_applicability))
        return pan_input_feild_in_tds_in_tax_applicability_locator

    def close_tax_applicability_feild_to_check_pan_no(self):
        try:
            wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
            close_tax_applicability_feild_to_check_pan_no_button_locator = wait.until(
                EC.element_to_be_clickable(self.close_tax_applicability_feild_to_check_pan_no_button))
            self.driver.execute_script("arguments[0].click();",
                                       close_tax_applicability_feild_to_check_pan_no_button_locator)
            return close_tax_applicability_feild_to_check_pan_no_button_locator
        except ElementClickInterceptedException:
            pass

    def check_pan_feild_in_main_page_to_pan_feild_in_additional_details(self):
        input1 = self.pan_input_feild()
        attribute_value = input1.get_attribute("value")
        # Instantiate the class CreateLedgerMasters
        call_class = CreateLedgerMasters(self.driver)

        # Call the method Pan_no_in_Tax_information from the instantiated class
        pan_locator = call_class.Pan_no_in_Tax_information()

        # Get the attribute "value" from the returned result
        value1 = pan_locator.get_attribute("value")

        if attribute_value == value1:
            print("pan no. in main page and pan no. in tds are equal")
        else:
            print("pan no. in main page and pan no. in tds are not equal")

    def enter_extra_value_in_pan_to_check_error(self):
        input1 = self.pan_input_feild()
        input1.send_keys("123456789")

    def error_msg_for_more_than_10_digits(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        attribute_value = self.pan_input_feild()
        # clear text and reenter value
        attribute_value1 = attribute_value.get_attribute("value")

        # Clear the input field by simulating backspace key presses
        time.sleep(2)
        for _ in range(len(attribute_value1)):
            attribute_value.send_keys(Keys.BACKSPACE)
            time.sleep(0.1)
        time.sleep(2)

    def residential_status_locator(self):
        # check default value
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        resendential_input_locator = wait.until(
            EC.presence_of_element_located(self.residential_status_input_feild))
        return resendential_input_locator

    def residential_status_default_value(self):
        Get_attribute = self.residential_status_locator().get_attribute("value")

        Expected_value = "Resident"
        if Get_attribute == Expected_value:
            print("Expected value and application value of residential status is same")
        else:
            print("Expected value and application value of residential status is not same")
        time.sleep(5)

    def click_on_resedential_status_drop_down(self):
        # click on residential status dropdown
        try:
            wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
            resendential_status_drop_down_locator = wait.until(
                EC.presence_of_element_located(self.resendential_status_drop_down))
            self.driver.execute_script("arguments[0].click();", resendential_status_drop_down_locator)
            return resendential_status_drop_down_locator
        except (ElementClickInterceptedException, TimeoutException):
            pass

    def resendential_status_list_elements(self):
        time.sleep(5)
        try:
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
        except TimeoutException:
            pass

    def click_on_resident_in_resential_dropdown_element(self):
        try:
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
            click_on_resident_in_resident_drop_down_locator = wait.until(
                EC.presence_of_element_located(self.click_on_resident_in_resident_drop_down))
            time.sleep(4)
            return click_on_resident_in_resident_drop_down_locator
        except ElementClickInterceptedException:
            pass

    def exact_click_on_resident_resendential_dropdown(self):
        exact_click = self.click_on_resident_in_resential_dropdown_element()
        self.driver.execute_script("arguments[0].click();", exact_click)

    def click_type_of_deductee_dropdown(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_type_of_deductee_dropdown_click_locator1 = wait.until(
            EC.presence_of_element_located(self.click_type_of_deductee_dropdown_click_locator))
        return click_type_of_deductee_dropdown_click_locator1

    def list_displays_if_resendential_dropdown_is_resident(self):
        Get_attribute = self.click_on_resedential_status_drop_down().get_attribute("value")
        print(Get_attribute)
        frd_list = ["Artificial Juridical Person", "Association of Persons", "Body of Individuals", "Company",
                    "Co-operative Society",
                    "Government", "Individual/HUF", "Local Authority", "Partnership Firm", "Others", "Firm",
                    "AOP (Companies as Members)"]
        if Get_attribute == "Resident":
            time.sleep(3)
            self.click_type_of_deductee_dropdown().click()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
            list_in_type_of_deductee_drop_down_when_resident_is_selected_in_resendential_status_drop_down_locator = wait.until(
                EC.presence_of_all_elements_located(
                    self.list_in_type_of_deductee_drop_down_when_resident_is_selected_in_resendential_status_drop_down))
            for element in list_in_type_of_deductee_drop_down_when_resident_is_selected_in_resendential_status_drop_down_locator:
                element_text = element.text
                if any(item in element_text for item in frd_list):
                    print(f"type of deductee elements to resident and frd list are equal,{element_text}")
                else:
                    print(f"type of deductee elements to resident and frd list are not equal,{element_text}")
                time.sleep(3)

    def list_displays_if_resendential_dropdown_is_non_resident(self):
        self.click_on_resedential_status_drop_down().click()
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_non_resident_in_resential_status_drop_down_locator = wait.until(
            EC.presence_of_element_located(self.click_on_non_resident_in_resential_status_drop_down))
        self.driver.execute_script("arguments[0].click();", click_on_non_resident_in_resential_status_drop_down_locator)
        time.sleep(4)
        Get_attribute = self.click_on_resedential_status_drop_down().get_attribute("value")
        print(Get_attribute)
        frd_list = ["Association of Persons", "AOP (Companies as Members)", "Artificial Juridical person",
                    "Body of Individuals", "Company",
                    "Co-operative Society", "Individual/HUF", "Firm", "Others"]
        if Get_attribute == "Non Resident":
            time.sleep(3)
            self.click_type_of_deductee_dropdown().click()
            wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
            list_in_type_of_deductee_drop_down_when_non_resident_is_selected_in_resendential_status_drop_down_locator = wait.until(
                EC.presence_of_all_elements_located(
                    self.list_in_type_of_deductee_drop_down_when_non_resident_is_selected_in_resendential_status_drop_down))
            for element in list_in_type_of_deductee_drop_down_when_non_resident_is_selected_in_resendential_status_drop_down_locator:
                element_text = element.text
                if any(item in element_text for item in frd_list):
                    print(f"type of deductee to non-resident elements and frd list are equal,{element_text}")
                else:
                    print(
                        f"type of deductee to non-resident elements elements and frd list are not equal,{element_text}")
                time.sleep(3)

    def Tds_deduction_preference_tool_tip_with_pan(self):
        self.pan_input_feild().send_keys("SDFG")
        # TDS input feild
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        tds_deduction_preference_input_locator = wait.until(
            EC.presence_of_element_located(self.tds_deduction_preference_input))
        Get_attribute = tds_deduction_preference_input_locator.get_attribute("value")
        if Get_attribute == "With PAN":
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
            check_tds_deduction_preference_too_tip = wait.until(
                EC.presence_of_element_located(self.Tds_deduction_preference_tool_tip_element))

            if check_tds_deduction_preference_too_tip.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(check_tds_deduction_preference_too_tip).perform()
                # Capture the text of the error message
                text = check_tds_deduction_preference_too_tip.get_attribute("aria-label")
                # Expected error message
                expected_text = "TDS will be deducted at the rate specified in the respective section."  # Replace with your expected error message
                if text == expected_text:
                    print("tool tip for 'with pan'  message matches the expected  message:", expected_text)
                else:
                    print("tool tip for 'with pan' message does not match the expected  message. Actual:",
                          expected_text)
            else:
                print("tool tip for 'with pan'  is not displayed")

    def Tds_deduction_preference_tool_tip_without_pan(self):
        attribute_value = self.pan_input_feild().get_attribute("value")
        # Clear the input field by simulating backspace key presses
        for _ in attribute_value:
            self.pan_input_feild().send_keys(Keys.BACKSPACE)
            time.sleep(0.1)
        # TDS input feild
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        tds_deduction_preference_input_locator = wait.until(
            EC.presence_of_element_located(self.tds_deduction_preference_input))
        Get_attribute = tds_deduction_preference_input_locator.get_attribute("value")
        if Get_attribute == "Without PAN":
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
            check_tds_deduction_preference_too_tip = wait.until(
                EC.presence_of_element_located(self.Tds_deduction_preference_tool_tip_element))
            if check_tds_deduction_preference_too_tip.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(check_tds_deduction_preference_too_tip).perform()
                # Capture the text of the error message
                text = check_tds_deduction_preference_too_tip.get_attribute("aria-label")
                # Expected error message
                expected_text = "TDS will be deducted at a higher rate."  # Replace with your expected error message
                if text == expected_text:
                    print("tool tip for 'without pan'  message matches the expected  message:", expected_text)
                else:
                    print("tool tip for 'without pan' message does not match the expected  message. Actual:",
                          expected_text)
            else:
                print("tool tip for 'without pan'  is not displayed")

    def Ignore_TDS_Threshold_limit_check_box_locator(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        ignore_tds_threshold_limit_locator = wait.until(
            EC.presence_of_element_located(self.ignore_tds_threshold_limit))
        self.driver.execute_script("arguments[0].click();", ignore_tds_threshold_limit_locator)

    def click_on_lower_deduction_details(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        lower_deduction_details_hidden_icon_locator = wait.until(
            EC.presence_of_element_located(self.lower_deduction_details_hidden_icon_click))
        self.driver.execute_script("arguments[0].click();", lower_deduction_details_hidden_icon_locator)
        print("button is clicked")

    def click_on_nature_of_payment_dropdown(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        nature_of_payment_drop_down_click_locator_element = wait.until(
            EC.presence_of_element_located(self.nature_of_payment_drop_down_click_locator))
        self.driver.execute_script("arguments[0].click();", nature_of_payment_drop_down_click_locator_element)

    def gather_nature_of_payment_list(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        nature_of_payment_list_elements = wait.until(
            EC.presence_of_all_elements_located(self.nature_of_payment_list))
        element = nature_of_payment_list_elements.text
        for item in element:
            print(item)
            time.sleep(2)
        else:
            print("no list")

    def click_on_tcs_element(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_tcs_locator = wait.until(
            EC.presence_of_element_located(self.click_on_tcs))
        self.driver.execute_script("arguments[0].click();", click_on_tcs_locator)

    def click_on_tcs_toggle_element(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_tcs_toggle_locator = wait.until(
            EC.presence_of_element_located(self.click_on_tcs_toggle))
        self.driver.execute_script("arguments[0].click();", click_on_tcs_toggle_locator)
        return click_on_tcs_toggle_locator

    def pan_feild_in_tcs_element(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        pan_input_feild_locator_element = wait.until(
            EC.presence_of_element_located(self.pan_input_feild_locator))
        attribute_value = pan_input_feild_locator_element.get_attribute("value")
        print(attribute_value)
        time.sleep(4)
        return pan_input_feild_locator_element

    def close_tcs_feild(self):
        # close
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        close_button_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.close_button_in_tcs))
        self.driver.execute_script("arguments[0].click();", close_button_in_tcs_locator)

    def compare_pan_with_main_page(self):
        time.sleep(3)
        # pan feild in main page
        CreateLedgerMasterss = CreateLedgerMasters(self.driver)
        mainpage_pan_attribute_value = CreateLedgerMasterss.Pan_no_in_Tax_information()
        time.sleep(4)
        attribute_value = self.pan_feild_in_tcs_element()
        if mainpage_pan_attribute_value == attribute_value:
            print("both are equal")
        else:
            print("both are not equal")
        time.sleep(3)

    def reclick_on_tax_applicability(self):
        self.click_on_tax_applicability()
        time.sleep(3)

    def reclick_on_tcs_element(self):
        self.click_on_tcs_element()
        time.sleep(3)

    def reclick_on_tcs_toggle(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_tcs_toggle_locator = wait.until(
            EC.presence_of_element_located(self.click_on_tcs_toggle))
        self.driver.execute_script("arguments[0].click();", click_on_tcs_toggle_locator)
        time.sleep(5)

    def check_error_msg_after_crossing_10_characters(self):
        # error message after enter 10 characters
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        pan_input_feild_locator_element = wait.until(
            EC.presence_of_element_located(self.pan_input_feild_locator))
        pan_input_feild_locator_element.send_keys("AEDFS4055E")
        time.sleep(4)
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_of_pan_feild_in_tcs_crossing_10_digits_locator = wait.until(
            EC.presence_of_element_located(self.error_message_of_pan_feild_in_tcs_crossing_10_digits))

        if error_message_of_pan_feild_in_tcs_crossing_10_digits_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_of_pan_feild_in_tcs_crossing_10_digits_locator).perform()
            time.sleep(3)
            # Capture the text of the error message
            error_message_text = error_message_of_pan_feild_in_tcs_crossing_10_digits_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "The maximum Character limit of 10 is reached"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message for  pan feild in TCS is not displayed")

    def click_on_resendential_status_drop_down(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_resendential_status_drop_down_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.click_on_resendential_status_drop_down_in_tcs))
        self.driver.execute_script("arguments[0].click();", click_on_resendential_status_drop_down_in_tcs_locator)

    def check_list_in_resendential_dropdown(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        resendential_dropdown_list_in_tcs_locator = wait.until(
            EC.presence_of_all_elements_located(self.resendential_dropdown_list_in_tcs))
        element_texts = []
        for element in resendential_dropdown_list_in_tcs_locator:
            # Get the text of the current element
            element_text = element.text
            # Append the text to the list
            element_texts.append(element_text)
        frd_list = ["Resident", "Non-Resident"]
        if any(item in element_texts for item in frd_list):
            print(f"resendential dropdown  elements and frd list are equal,{element_texts}")
        else:
            print(f"resendential dropdown  elements and frd list are equal,{element_texts}")

    def select_resident_in_resendential_drop_down_in_tcs(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_resident_in_resendential_status_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.click_on_resident_in_resendential_status_in_tcs))
        self.driver.execute_script("arguments[0].click();", click_on_resident_in_resendential_status_in_tcs_locator)

    def collect_type_of_collectee_list_in_when_resident(self):
        # click type of collectee drop down
        time.sleep(6)
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_type_of_collectee_dropdown_locator = wait.until(
            EC.presence_of_element_located(self.click_on_type_of_collectee_dropdown))
        self.driver.execute_script("arguments[0].click();", click_on_type_of_collectee_dropdown_locator)
        return click_on_type_of_collectee_dropdown_locator

    def list_of_type_of_collectee_loop_tcs_resident(self):
        # Iterate through each element in click_on_type_of_collectee_dropdown_locator
        # list in drop down when it is resident
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        type_of_collectee_drop_down_in_tcs_for_resident_list = wait.until(
            EC.presence_of_all_elements_located(self.type_of_collectee_drop_down_in_tcs_for_resident))

        element_texts = []
        for element in type_of_collectee_drop_down_in_tcs_for_resident_list:
            try:
                # Get the text of the current element
                element_text = element.text
                # Append the text to the list

                element_texts.append(element_text)
                time.sleep(2)
            except (StaleElementReferenceException, TimeoutException):
                pass
        print(element_texts)
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        resendential_status_input_feild_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.resendential_status_input_feild_in_tcs))
        Attribute_value = resendential_status_input_feild_in_tcs_locator.get_attribute("value")
        time.sleep(3)
        if Attribute_value == "Resident":
            frd_list = ["Artificial Juridcial Person", "Association of Persons", "Body of Individuals", "Company",
                        "Co-operative Society", "Government", "Individual/HUF", "Local Authority", "Partnership Firm",
                        "Others",
                        "Firm", "AOP (Companies as Members)"]
            if any(item in element_texts for item in frd_list):
                print(f"type of deductee to non-resident elements and frd list are equal,{element_texts}")
            else:
                print(
                    f"type of deductee to non-resident elements elements and frd list are not equal,{element_texts}")

    def click_on_non_resident_in_resendential_status_in_tcs_element(self):
        self.click_on_resendential_status_drop_down()
        # select non-resident
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_non_resident_in_resendential_status_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.click_on_non_resident_in_resendential_status_in_tcs))
        self.driver.execute_script("arguments[0].click();", click_on_non_resident_in_resendential_status_in_tcs_locator)

        self.collect_type_of_collectee_list_in_when_resident()

        # type of collectee list
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        type_of_collectee_dropdown_list_for_non_resident_lists = wait.until(
            EC.presence_of_all_elements_located(self.type_of_collectee_dropdown_list_for_non_resident))

        element_texts = []
        for element in type_of_collectee_dropdown_list_for_non_resident_lists:
            try:
                # Get the text of the current element
                element_text = element.text
                # Append the text to the list

                element_texts.append(element_text)
                time.sleep(2)
            except (StaleElementReferenceException, TimeoutException):
                pass
        print(element_texts)
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        resendential_status_input_feild_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.resendential_status_input_feild_in_tcs))
        Attribute_value = resendential_status_input_feild_in_tcs_locator.get_attribute("value")
        time.sleep(3)
        if Attribute_value == "Non Resident":
            frd_list = ["Association of Persons", "AOP (Companies as Members)", "Artificial Juridical person",
                        "Body of Individuals", "Company",
                        "Co-operative Society", "Individual/HUF", "Firm", "Others"]
            if any(item in element_texts for item in frd_list):
                print(f"type of deductee to non-resident elements and frd list are equal,{element_texts}")
            else:
                print(
                    f"type of deductee to non-resident elements elements and frd list are not equal,{element_texts}")

    def TCS_collection_preference_list(self):
        # click_on_dropdown
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_tcs_collection_preference_dropdown_click_locator = wait.until(
            EC.presence_of_element_located(self.click_tcs_collection_preference_dropdown_click))
        self.driver.execute_script("arguments[0].click();", click_tcs_collection_preference_dropdown_click_locator)

        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        TCS_collection_preference_list_elements_locator = wait.until(
            EC.presence_of_all_elements_located(self.TCS_collection_preference_list_elements))
        frd_list = ["With PAN", "Without PAN"]
        Element_texts = []
        for element in TCS_collection_preference_list_elements_locator:
            element_text = element.text
            Element_texts.append(element_text)
            if any(item in Element_texts for item in frd_list):
                print("TCS collection preference list element is equal to frd")
            else:
                print("TCS collection preference list element is not equal to frd")
        # click with pan
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_with_pan_in_tcs_collection_preference_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.click_on_with_pan_in_tcs_collection_preference_in_tcs))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_with_pan_in_tcs_collection_preference_in_tcs_locator)
        time.sleep(5)

    def click_on_Ignore_threshold_limit_check_box_in_tcs(self):
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_Ignore_threshold_limit_check_box_in_tcs_element_locator = wait.until(
            EC.presence_of_element_located(self.click_on_Ignore_threshold_limit_check_box_in_tcs_element))
        ActionChains(self.driver).move_to_element(
            click_on_Ignore_threshold_limit_check_box_in_tcs_element_locator).perform()
        self.driver.execute_script("arguments[0].click();",
                                   click_on_Ignore_threshold_limit_check_box_in_tcs_element_locator)

    def click_on_lower_deduction_details_in_tcs_element(self):
        try:
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            click_on_lower_deduction_details_in_tcs_locator = wait.until(
                EC.visibility_of_element_located(self.click_on_lower_deduction_details_in_tcs))
            ActionChains(self.driver).move_to_element(click_on_lower_deduction_details_in_tcs_locator).click().perform()
        except TimeoutException:
            pass

    def nature_of_goods_drop_down_in_tcs(self):
        try:
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            click_on_nature_of_goods_dropdown_click_in_tcs_locator = wait.until(
                EC.element_to_be_clickable(self.click_on_nature_of_goods_dropdown_click_in_tcs))
            ActionChains(self.driver).move_to_element(
                click_on_nature_of_goods_dropdown_click_in_tcs_locator).perform()
            self.driver.execute_script("arguments[0].click();", click_on_nature_of_goods_dropdown_click_in_tcs_locator)
            time.sleep(3)
            actions = ActionChains(self.driver)
            actions.send_keys(Keys.ENTER).perform()
            time.sleep(3)
        except (TimeoutException, StaleElementReferenceException):
            pass

    def list_of_nature_of_goods_in_tcs_in_create_ledger(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        nature_of_goods_list_in_create_ledger_in_tcs_locator = wait.until(
            EC.presence_of_all_elements_located(self.nature_of_goods_list_in_create_ledger_in_tcs))
        Element_texts = []
        for element in nature_of_goods_list_in_create_ledger_in_tcs_locator:
            element_text = element.text
            Element_texts.append(element_text)
        print(Element_texts)
        time.sleep(3)

    def select_an_element_and_reopen_nature_of_goods_dropdown(self):
        # select any element
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        select_an_element_in_parking_lot_in_nature_of_goods_locator = wait.until(
            EC.element_to_be_clickable(self.select_an_element_in_parking_lot_in_nature_of_goods))
        self.driver.execute_script("arguments[0].click();", select_an_element_in_parking_lot_in_nature_of_goods_locator)
        time.sleep(2)
        # actions = ActionChains(self.driver)
        # actions.send_keys(Keys.ENTER).perform()

    def click_on_provision_drop_down(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_provision_drop_down_in_tcs_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_provision_drop_down_in_tcs))
        self.driver.execute_script("arguments[0].click();", click_on_provision_drop_down_in_tcs_locator)
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()

    def gather_list_in_provision_in_tcs(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        provision_list_in_tcs_locator_list = wait.until(
            EC.presence_of_all_elements_located(self.provision_list_in_tcs))
        Element_texts = []
        for element in provision_list_in_tcs_locator_list:
            element_text = element.text
            Element_texts.append(element_text)
        print(Element_texts)

    def click_on_element_in_provision_in_tcs(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_provision_element_206_in_tcs_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_provision_element_206_in_tcs))
        self.driver.execute_script("arguments[0].click();", click_on_provision_element_206_in_tcs_locator)

    def click_on_certificate_details_in_lower_deduction_details_in_tcs(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        certificate_details_input_feild_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.certificate_details_input_feild_in_tcs))
        certificate_details_input_feild_in_tcs_locator.send_keys("Dinesh123@#4441233312333333")
        time.sleep(2)

    def check_error_msg_in_certificate_details_after_20(self):
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()

        # error message
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

    def error_msg_for_empty_input_in_applicable_from_in_tcs(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_in_for_empty_input_in_applicable_from_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_in_for_empty_input_in_applicable_from_in_tcs))

        if error_msg_in_for_empty_input_in_applicable_from_in_tcs_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_in_for_empty_input_in_applicable_from_in_tcs_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_in_for_empty_input_in_applicable_from_in_tcs_locator.get_attribute(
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

    def applicable_from_date_in_lower_deduction_details_in_tcs(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        applicable_from_date_in_lower_deduction_details_locator_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.applicable_from_date_in_lower_deduction_details_locator_in_tcs))
        applicable_from_date_in_lower_deduction_details_locator_in_tcs_locator.send_keys("10/12/2024")
        time.sleep(2)
        attribute_value = applicable_from_date_in_lower_deduction_details_locator_in_tcs_locator.get_attribute("value")

        # Clear the input field by simulating backspace key presses
        for _ in attribute_value:
            applicable_from_date_in_lower_deduction_details_locator_in_tcs_locator.send_keys(Keys.BACKSPACE)
            time.sleep(0.1)
        time.sleep(2)
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        applicable_from_date_in_lower_deduction_details_locator_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.applicable_from_date_in_lower_deduction_details_locator_in_tcs))
        applicable_from_date_in_lower_deduction_details_locator_in_tcs_locator.send_keys("22/33/2024")

    def error_msg_for_improper_dae_format_in_applicable_from_in_tcs(self):
        # error msg  for improper date format
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_invalid_date_format_in_applicable_From_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_invalid_date_format_in_applicable_From_in_tcs))

        if error_msg_for_invalid_date_format_in_applicable_From_in_tcs_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_invalid_date_format_in_applicable_From_in_tcs_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_invalid_date_format_in_applicable_From_in_tcs_locator.get_attribute(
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
        time.sleep(2)

    def error_msg_for_before_beggining_date_in_applicable_from_tcs(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        applicable_from_date_in_lower_deduction_details_locator_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.applicable_from_date_in_lower_deduction_details_locator_in_tcs))
        attribute_value = applicable_from_date_in_lower_deduction_details_locator_in_tcs_locator.get_attribute(
            "value")

        # Clear the input field by simulating backspace key presses
        for _ in attribute_value:
            applicable_from_date_in_lower_deduction_details_locator_in_tcs_locator.send_keys(Keys.BACKSPACE)
            time.sleep(0.1)
        time.sleep(2)
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        applicable_from_date_in_lower_deduction_details_locator_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.applicable_from_date_in_lower_deduction_details_locator_in_tcs))
        applicable_from_date_in_lower_deduction_details_locator_in_tcs_locator.send_keys("20/10/2020")
        # error msg for before begging date
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        attribute_value1 = applicable_from_date_in_lower_deduction_details_locator_in_tcs_locator.get_attribute("value")
        # Clear the input field by simulating backspace key presses
        for _ in attribute_value1:
            applicable_from_date_in_lower_deduction_details_locator_in_tcs_locator.send_keys(Keys.BACKSPACE)
            time.sleep(0.1)
        time.sleep(2)
        applicable_from_date_in_lower_deduction_details_locator_in_tcs_locator.send_keys("10/12/2024")

    def applicable_to_date_empty_error_message_in_tcs(self):
        # error msg for before begging date
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_for_empty_input_applicable_to_date_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.error_message_for_empty_input_applicable_to_date_in_tcs))

        if error_message_for_empty_input_applicable_to_date_in_tcs_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_for_empty_input_applicable_to_date_in_tcs_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_for_empty_input_applicable_to_date_in_tcs_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Applicable To Date is mandatory"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable to date  for empty input is not displayed")

    def input_feild_of_applicable_to_in_tcs(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        Applicable_to_input_feild = wait.until(EC.presence_of_element_located(self.applicable_to_input_feild_in_tcs))
        Applicable_to_input_feild.send_keys("10/12/2024")
        time.sleep(2)
        attribute_value = Applicable_to_input_feild.get_attribute(
            "value")

        # Clear the input field by simulating backspace key presses
        for _ in attribute_value:
            Applicable_to_input_feild.send_keys(Keys.BACKSPACE)
            time.sleep(0.1)
        time.sleep(2)

    def error_message_for_improper_date_format_in_tcs(self):
        # improper format
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        Applicable_to_input_feild = wait.until(EC.presence_of_element_located(self.applicable_to_input_feild_in_tcs))
        Applicable_to_input_feild.send_keys("10/33/2022")

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_for_improper_date_format_of_applicable_to_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.error_message_for_improper_date_format_of_applicable_to_in_tcs))

        if error_message_for_improper_date_format_of_applicable_to_in_tcs_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_message_for_improper_date_format_of_applicable_to_in_tcs_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_for_improper_date_format_of_applicable_to_in_tcs_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Invalid Date"  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable to date  for wrong input is not displayed")

    def check_applicable_to_date_cannot_be_prior_to_applicable_from_date_in_tcs(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        Applicable_to_input_feild = wait.until(EC.presence_of_element_located(self.applicable_to_input_feild_in_tcs))
        attribute_value = Applicable_to_input_feild.get_attribute(
            "value")

        # Clear the input field by simulating backspace key presses
        for _ in attribute_value:
            Applicable_to_input_feild.send_keys(Keys.BACKSPACE)
            time.sleep(0.1)
        time.sleep(2)
        Applicable_to_input_feild.send_keys("10/12/2023")
        # error message
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_for_applicable_to_date_before_to_applicable_from_date_locator = wait.until(
            EC.presence_of_element_located(self.error_message_for_applicable_to_date_before_to_applicable_from_date))

        if error_message_for_applicable_to_date_before_to_applicable_from_date_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_for_applicable_to_date_before_to_applicable_from_date_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_for_applicable_to_date_before_to_applicable_from_date_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "To Date cannot be prior to Applicable From."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in Applicable to date  before to from date  is not displayed")

    def tcs_error_message_for_100th_value_in_tcs(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        tcs_input_feild_in_tcs_locator = wait.until(EC.presence_of_element_located(self.tcs_input_feild_in_tcs))
        tcs_input_feild_in_tcs_locator.send_keys("1000")
        # error msg more than 1000
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_of_more_than_100_value_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.error_message_of_more_than_100_value_in_tcs))

        if error_message_of_more_than_100_value_in_tcs_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_of_more_than_100_value_in_tcs_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_of_more_than_100_value_in_tcs_locator.get_attribute(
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

    def enter_value_in_tcs_like_100_dot_error_msg_in_tcs(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        tcs_input_feild_in_tcs_locator = wait.until(EC.presence_of_element_located(self.tcs_input_feild_in_tcs))
        tcs_input_feild_in_tcs_locator.send_keys(".")
        # error msg
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        error_message_for_value_with_only_decimals_like_dot_in_tcs_locator = wait.until(
            EC.presence_of_element_located(self.error_message_for_value_with_only_decimals_like_dot_in_tcs))

        if error_message_for_value_with_only_decimals_like_dot_in_tcs_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_message_for_value_with_only_decimals_like_dot_in_tcs_locator).perform()
            # Capture the text of the error message
            error_message_text = error_message_for_value_with_only_decimals_like_dot_in_tcs_locator.get_attribute(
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

    def error_msg_in_tcs_enter_more_than_4_decimals_in_tcs(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        tcs_input_feild_in_tcs_locator = wait.until(EC.presence_of_element_located(self.tcs_input_feild_in_tcs))
        tcs_input_feild_in_tcs_locator.send_keys("567898")
        # error msg
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

    time.sleep(4)

    def click_on_add_record_in_lower_deduction_details_in_tcs(self):
        try:
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            click_on_add_record_in_lower_deduction_details_in_tcs_element_locator = wait.until(
                EC.element_to_be_clickable(self.click_on_add_record_in_lower_deduction_details_in_tcs_element))
            ActionChains(self.driver).move_to_element(
                click_on_add_record_in_lower_deduction_details_in_tcs_element_locator).click().perform()
            print("add button clicked")
            # self.driver.execute_script("arguments[0].click();",
            #                            click_on_add_record_in_lower_deduction_details_in_tcs_element_locator)
        except TimeoutException:
            pass

    def click_on_delete_button_in_lower_deduction_details_in_tcs(self):
        try:
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            click_on_delete_button_in_lower_deduction_details_in_tcs_element_locator = wait.until(
                EC.element_to_be_clickable(self.click_on_delete_button_in_lower_deduction_details_in_tcs_element))
            print("Dinesh...delete button")
            ActionChains(self.driver).move_to_element(
                click_on_delete_button_in_lower_deduction_details_in_tcs_element_locator).click().perform()
            # self.driver.execute_script("arguments[0].click();",
            #                            click_on_delete_button_in_lower_deduction_details_in_tcs_element_locator)
        except TimeoutException:
            pass

    time.sleep(5)

    def click_on_msme_in_tcs(self):
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys(Keys.ARROW_RIGHT).key_up(Keys.CONTROL).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys(Keys.ARROW_LEFT).key_up(Keys.CONTROL).perform()

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_msme_locator = wait.until(EC.element_to_be_clickable(self.click_on_msme))
        self.driver.execute_script("arguments[0].click();", click_on_msme_locator)

    def default_value_in_registration_type_drop_down_in_msme_in_tcs(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_msme_locator = wait.until(
            EC.element_to_be_clickable(self.default_value_in_registration_type_drop_down_in_msme_in_tcs_element))
        Attribute_value = click_on_msme_locator.get_attribute("value")
        Expected_value = "Unknown"
        if Expected_value == Attribute_value:
            print("Expected value and attribute value of default value in registration type dropdown are equal")
        else:
            print("Expected value and attribute value of default value in registration type dropdown are not equal")

    def check_registration_type_list_with_frd_list_in_msme_in_tcs(self):
        # click_on_drop_down
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_registration_type_drop_down_in_msme_in_tcs_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_registration_type_drop_down_in_msme_in_tcs))
        self.driver.execute_script("arguments[0].click();", click_on_registration_type_drop_down_in_msme_in_tcs_locator)

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        registration_type_list_in_msme_in_tcs_list = wait.until(
            EC.presence_of_all_elements_located(self.registration_type_list_in_msme_in_tcs))

        element_texts = []
        for element in registration_type_list_in_msme_in_tcs_list:
            try:
                # Get the text of the current element
                element_text = element.text
                # Append the text to the list

                element_texts.append(element_text)
                time.sleep(2)
            except (StaleElementReferenceException, TimeoutException):
                pass
        print(element_texts)
        frd_list = ["Medium", "Micro", "Small", "Unknown", "Not Applicable"]
        if any(item in element_texts for item in frd_list):
            print(f"type of deductee to non-resident elements and frd list are equal,{element_texts}")
        else:
            print(
                f"type of deductee to non-resident elements elements and frd list are not equal,{element_texts}")
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_small_element_in_registration_type_dropdown_in_tcs_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_small_element_in_registration_type_dropdown_in_tcs))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_small_element_in_registration_type_dropdown_in_tcs_locator)

    def Date_of_registration_input_feild_in_msme(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        date_of_registration_feild_input_element = wait.until(
            EC.presence_of_element_located(self.date_of_registration_feild_input))
        date_of_registration_feild_input_element.send_keys("10/22/2222")
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()

        # error msg
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

    def udyam_registration_number_in_msme(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        udyam_registration_number_in_msme_element_locator = wait.until(
            EC.presence_of_element_located(self.udyam_registration_number_in_msme_element))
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

    def error_msg_in_udyam_registration_no_in_msme(self):
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        udyam_registration_number_in_msme_element_locator = wait.until(
            EC.presence_of_element_located(self.udyam_registration_number_in_msme_element))
        Attribute_value = udyam_registration_number_in_msme_element_locator.get_attribute("value")
        for _ in Attribute_value:
            udyam_registration_number_in_msme_element_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        udyam_registration_number_in_msme_element_locator.send_keys("-123")
        # error msg
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        #  error message for decimals
        Attribute_value = udyam_registration_number_in_msme_element_locator.get_attribute("value")
        for _ in Attribute_value:
            udyam_registration_number_in_msme_element_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        udyam_registration_number_in_msme_element_locator.send_keys("10.0000")

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        # enter normal value to close the tab
        udyam_registration_number_in_msme_element_locator = wait.until(
            EC.presence_of_element_located(self.udyam_registration_number_in_msme_element))
        Attribute_value = udyam_registration_number_in_msme_element_locator.get_attribute("value")
        for _ in Attribute_value:
            udyam_registration_number_in_msme_element_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        udyam_registration_number_in_msme_element_locator.send_keys("100")

    def close_tax_applicability_page(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_close_button_of_tax_applicability_locator = wait.until(
            EC.element_to_be_clickable(self.click_close_button_of_tax_applicability))
        ActionChains(self.driver).move_to_element(
            click_close_button_of_tax_applicability_locator).click().perform()
        print("close button clicked")
        # self.driver.execute_script("arguments[0].click();",
        #                            click_on_add_record_in_lower_deduction_details_in_tcs_element_locator)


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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        # get list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        country_list_get_lists = wait.until(
            EC.presence_of_all_elements_located(self.country_list_get))
        print("\033[94mList of elements in the country drop-down:\033[0m")
        Element_texts = []
        for element in country_list_get_lists:
            element_text = element.text
            Element_texts.append(element_text)
        print(Element_texts)

        # click other country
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
                wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
                state_drop_down_click_locator = wait.until(
                    EC.presence_of_element_located(self.state_drop_down_click))
                if state_drop_down_click_locator.is_displayed():
                    print("For other than india selected,state  drop down is displayed")
            except (TimeoutException, AttributeError):
                pass
        else:
            print("For other India selection,state drop down is not displayed")

    def state_drop_down(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        # negative value
        Attribute_value = pincode_in_Address_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            pincode_in_Address_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        pincode_in_Address_feild_locator.send_keys("-1")

        # error msg
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        time.sleep(5)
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        # GST feild in main page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        GST_IN_input_feild_main_page_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild_main_page))
        GST_IN_input_feild_main_page_locator.send_keys("37AEDFS4055E1Z3")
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
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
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

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        GST_IN_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild))
        Attribute_value = GST_IN_input_feild_locator.get_attribute("value")

        for _ in Attribute_value:
            GST_IN_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        GST_IN_input_feild_locator.send_keys("37AEDFS4055E1Z4")
        # error msg
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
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

    def click_on_copy_to_shipping_address(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_copy_to_shipping_address_check_box_click = wait.until(
            EC.element_to_be_clickable(self.click_on_copy_to_shipping_address_check_box))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_copy_to_shipping_address_check_box_click)
        time.sleep(5)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

    def check_default_tag_edit_delete_in_saved_details(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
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
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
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
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_back_edit_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_back_edit_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_back_edit_page_locator).perform()
        time.sleep(2)
        self.driver.execute_script("arguments[0].click();", click_back_edit_page_locator)

    def change_another_saved_value_to_default_by_clicking_mark_as_default(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_mark_as_default_to_make_it_default_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_mark_as_default_to_make_it_default))
        self.driver.execute_script("arguments[0].click();", click_on_mark_as_default_to_make_it_default_locator)
        print("mark as default changed to default")
        # click elipses to display delete button
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_elipses_in_other_billing_address_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_in_other_billing_address))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_elipses_in_other_billing_address_locator)

        # wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        # click_delete_button_in_mark_as_default_other_than_default_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_delete_button_in_mark_as_default_other_than_default))
        # self.driver.execute_script("arguments[0].click();",
        #                            click_delete_button_in_mark_as_default_other_than_default_locator)

        # another route to delete
        # actions = ActionChains(self.driver)
        # actions.send_keys(Keys.ARROW_DOWN).perform()
        # time.sleep(2)
        # actions = ActionChains(self.driver)
        # actions.send_keys(Keys.ENTER).perform()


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
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_RIGHT).perform()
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        # get list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        country_list_get_lists = wait.until(
            EC.presence_of_all_elements_located(self.country_list_get))
        print("\033[94mList of elements in the country drop-down:\033[0m")
        Element_texts = []
        for element in country_list_get_lists:
            element_text = element.text
            Element_texts.append(element_text)
        print(Element_texts)

        # click other country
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
                wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
                state_drop_down_click_locator = wait.until(
                    EC.presence_of_element_located(self.state_drop_down_click))
                if state_drop_down_click_locator.is_displayed():
                    print("For other than india selected,state  drop down is displayed")
            except (TimeoutException, AttributeError):
                pass
        else:
            print("For other India selection,state drop down is not displayed")

    def state_drop_down_click_shipping_details(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        # negative value
        Attribute_value = pincode_in_Address_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            pincode_in_Address_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        pincode_in_Address_feild_locator.send_keys("-1")

        # error msg
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        time.sleep(5)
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        GST_IN_input_feild_main_page_locator.send_keys("37AEDFS4055E1Z3")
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
        Attribute_value1 = GST_IN_input_feild_main_page_locator.get_attribute("value")
        if Attribute_value == Attribute_value1:
            print("GSTIN value entered in main page reflected in Business information address page")
        else:
            print("GSTIN value entered in main page not reflected in Business information address page")

    def GST_IN_error_messages_in_shipping_address(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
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

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        GST_IN_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.GST_IN_input_feild))
        Attribute_value = GST_IN_input_feild_locator.get_attribute("value")

        for _ in Attribute_value:
            GST_IN_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        GST_IN_input_feild_locator.send_keys("37AEDFS4055E1Z4")
        # error msg
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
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
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_elipses_in_add_billing_details_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_elipses_in_add_billing_details))
        self.driver.execute_script("arguments[0].click();",
                                   click_on_elipses_in_add_billing_details_locator)

    def Edit_button_in_after_saving_shipping_details(self):
        # edit button
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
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
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_back_edit_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_back_edit_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_back_edit_page_locator).perform()
        time.sleep(2)
        self.driver.execute_script("arguments[0].click();", click_back_edit_page_locator)

    def change_another_saved_value_to_default_by_clicking_mark_as_default(self):
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_mark_as_default_to_make_it_default_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_mark_as_default_to_make_it_default))
        self.driver.execute_script("arguments[0].click();", click_on_mark_as_default_to_make_it_default_locator)
        print("mark as default changed to default")

        # click elipses to display delete button
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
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
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)
        # billing address name feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        name_input_feild_in_billing_details_locator = wait.until(
            EC.presence_of_element_located(self.name_input_feild_in_billing_details_billing_address))
        name_input_feild_in_billing_details_locator.send_keys("Dinesh")
        # billing address pincode
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        pincode_in_Address_feild_locator = wait.until(
            EC.presence_of_element_located(self.pincode_in_Address_feild_billing_address))
        pincode_in_Address_feild_locator.send_keys("531002")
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
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.SPACE).perform()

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
        print("view less button clicked")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()


class BusinessInformationBanking:
    def __init__(self, driver):
        self.driver = driver
        self.click_on_banking = (By.XPATH, '//button[normalize-space(text())="Banking"]')
        self.name_feild_in_bank_account_details = (By.XPATH, '//input[@name="accountHolderName" and @id="ba1"]')
        self.click_on_bank_account_details = (By.XPATH, '//p[normalize-space(text())="Bank Account Details"]')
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
        self.click_on_business_information_element = (
            By.XPATH, '//span[normalize-space(text())="Business Information"]')
        self.beneficiary_code_input = (
            By.XPATH, '//input[@id="bc20" and @name="beneficiaryDetails[0].beneficiaryCode"]')
        self.click_on_add_record_in_beneficiary_code = (By.XPATH, '//button[@id="ADDBEN"]')
        self.delete_button_in_beneficiary_code = (By.XPATH, '(//button[@class="btn btn-link text-danger btn-sm"])[2]')

    def shift_to_banking_feild(self):
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys(Keys.ARROW_RIGHT).key_up(Keys.CONTROL).perform()
        time.sleep(3)

        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys(Keys.ARROW_LEFT).key_up(Keys.CONTROL).perform()
        time.sleep(3)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_banking_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_banking))
        self.driver.execute_script("arguments[0].click();", click_on_banking_locator)

        # click hidden icon
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(5)

    def name_feild(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_bank_account_details_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_bank_account_details))
        self.driver.execute_script("arguments[0].click();", click_on_bank_account_details_locator)
        time.sleep(3)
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        Attribute_value1 = name_feild_in_bank_account_details_locator.get_attribute("value")
        for _ in Attribute_value1:
            name_feild_in_bank_account_details_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        account_number_in_bank_account_details_locator = wait.until(
            EC.presence_of_element_located(self.account_number_in_bank_account_details))
        account_number_in_bank_account_details_locator.send_keys("123")
        # error msg for empty
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        #  maximum characters
        Attribute_value1 = account_number_in_bank_account_details_locator.get_attribute("value")
        for _ in Attribute_value1:
            account_number_in_bank_account_details_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        text = "1234567" * 10
        account_number_in_bank_account_details_locator.send_keys(text)
        # error msg for max characters
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        Attribute_value2 = account_number_in_bank_account_details_locator.get_attribute("value")
        for _ in Attribute_value2:
            account_number_in_bank_account_details_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        account_number_in_bank_account_details_locator.send_keys("-1")
        #  error msg for negative value
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        # wrong entry
        Attribute_value1 = upi_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            upi_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        upi_input_feild_locator.send_keys("dineshkumar.pentakota1")
        # error msg
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        Attribute_value2 = upi_input_feild_locator.get_attribute("value")
        for _ in Attribute_value2:
            upi_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        upi_input_feild_locator.send_keys("dineshkumar.pentakota1@ybl")
        # check default tag for correct upi id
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        #     error msg for 2 nd upi id
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        # click on yes button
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

        # search box in ledgers list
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
        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_CreateButton_On_MainPage_locator = wait.until(
            EC.element_to_be_clickable(self.click_CreateButton_On_MainPage))
        self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage_locator)

        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_masters_in_create_ledger_locator = wait.until(
            EC.element_to_be_clickable(self.click_masters_in_create_ledger))
        self.driver.execute_script("arguments[0].click();", Click_masters_in_create_ledger_locator)

        wait = WebDriverWait(self.driver, timeout=10, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_on_ledgers = wait.until(
            EC.element_to_be_clickable(self.click_on_ledgers_locator))
        actions = ActionChains(self.driver)
        actions.move_to_element(Click_on_ledgers).click().perform()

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

        # click on add record
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_add_record_in_beneficiary_code_locator = wait.until(
            EC.presence_of_element_located(self.click_on_add_record_in_beneficiary_code))
        time.sleep(2)
        for _ in range(2):
            actions = ActionChains(self.driver)
            actions.move_to_element(click_on_add_record_in_beneficiary_code_locator).click().perform()
            time.sleep(2)

        # delete button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        delete_button_in_beneficiary_code_click = wait.until(
            EC.visibility_of_element_located(self.delete_button_in_beneficiary_code))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(delete_button_in_beneficiary_code_click).click().perform()
        time.sleep(2)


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

    def shift_to_contact_persons(self):
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys(Keys.RIGHT).key_up(Keys.CONTROL).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys(Keys.RIGHT).key_up(Keys.CONTROL).perform()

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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        email_input_feild_locator.send_keys("pentakota@")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        email_input_feild_locator.send_keys("gmail.com")
        time.sleep(3)
        # other domain email
        Attribute_value3 = email_input_feild_locator.get_attribute("value")
        for _ in Attribute_value3:
            email_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        email_input_feild_locator.send_keys("dinesh@kitaab.")
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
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
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_mark_as_default_button_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_mark_as_default_button))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_mark_as_default_button_locator).click().perform()

        #  click mark as default in elipses list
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

        # edit in second saved options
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        Attribute_value1 = tenure_start_date_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            tenure_start_date_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        wrong_date1 = "10/22/2020"
        tenure_start_date_input_feild_locator.send_keys(wrong_date1)
        # error message
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        Attribute_value1 = tenure_end_date_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            tenure_end_date_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        wrong_date1 = "10/22/2020"
        tenure_end_date_input_feild_locator.send_keys(wrong_date1)

        # error message
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

        # click on mark as default
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_mark_as_default_in_saved_tenure_dates_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_mark_as_default_in_saved_tenure_dates))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_mark_as_default_in_saved_tenure_dates_locator).click().perform()

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(3)

    def NOtes_text_area_check(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        Notes_text_area_input_locator = wait.until(
            EC.presence_of_element_located(self.Notes_text_area_input))
        text = "ASD123@###$er  :-sd" * 11
        Notes_text_area_input_locator.send_keys(text)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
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

    def click_on_opening_balance(self):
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, timeout=20, poll_frequency=3, ignored_exceptions=[TimeoutException])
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

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_maintain_bill_bill_locator = wait.until(
            EC.presence_of_element_located(self.click_on_maintain_bill_bill))
        if click_on_maintain_bill_bill_locator.is_selected():
            actions = ActionChains(self.driver)
            actions.send_keys(Keys.ESCAPE).perform()
            time.sleep(2)
            actions = ActionChains(self.driver)
            actions.key_down(Keys.ALT).send_keys('o').key_up(Keys.ALT).perform()
            try:
                wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        due_date_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.due_date_input_feild))
        due_date_input_feild_locator.send_keys("10/12/")

        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        time.sleep(2)
        # error msg
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        bill_date_input_in_bill_wise_break_up_locator = wait.until(
            EC.presence_of_element_located(self.bill_date_input_in_bill_wise_break_up))
        Attribute_value = bill_date_input_in_bill_wise_break_up_locator.get_attribute("value")
        print(Attribute_value)

        if Attribute_value > Attribute_value3:
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        Amount_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.Amount_input_feild))
        Attribute_value = Amount_input_feild_locator.get_attribute("value")

        if Attribute_value == "":
            wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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

        # click on add record
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_add_record_in_bill_wise_break_up_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_add_record_in_bill_wise_break_up))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_add_record_in_bill_wise_break_up_locator).click().perform()

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        bill_date_input_in_bill_wise_break_up_locator = wait.until(
            EC.presence_of_element_located(self.bill_date_input_in_bill_wise_break_up_in_2nd_row))
        bill_date_input_in_bill_wise_break_up_locator.send_keys("10/12/2021")

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        reference_name_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.reference_name_input_feild_second_row))
        reference_name_input_feild_locator.send_keys("pentakota.Hymavathi")

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
        due_date_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.due_date_input_feild_second_row))
        due_date_input_feild_locator.send_keys("12/12/2022")

        wait = WebDriverWait(self.driver, 20, poll_frequency=3, ignored_exceptions=[Exception])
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
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)


class Attachments:
    def __init__(self, driver):
        self.driver = driver
        self.click_on_add_attachments = (By.XPATH, '//button[@id="Abtn"]')
        self.file_uploaded_successfully_toast_message = (
            By.XPATH, '//div[normalize-space(text())="File uploaded successfully."]')
        self.click_on_delete_buttons_in_attachments = (
            By.XPATH, '(//button[@class="btn btn-link text-danger btn-sm"])[2]')

    def add_attachments(self):
        actions = ActionChains(self.driver)
        actions.key_down(Keys.ALT).send_keys('u').key_up(Keys.ALT).perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_add_attachments_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_add_attachments))
        time.sleep(2)
        actions = ActionChains(self.driver)
        try:
            actions.move_to_element(
                click_on_add_attachments_locator).click().perform()
        except StaleElementReferenceException:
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
        time.sleep(3)

        # PNG File
        click_on_add_attachments_locator.click()
        time.sleep(2)
        keyboard = Controller()
        time.sleep(3)
        keyboard.type("C:\\Users\\Dinesh\\Downloads\\IMG_20240312_173013.jpg")
        time.sleep(3)
        keyboard.press(Key.enter)
        time.sleep(2)
        keyboard.release(Key.enter)
        time.sleep(3)

        # Excel File
        click_on_add_attachments_locator.click()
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
            EC.element_to_be_clickable(self.file_uploaded_successfully_toast_message))
        time.sleep(2)
        Actual_text = file_uploaded_successfully_toast_message_locator.text
        Expected_text = "File uploaded successfully."
        if Expected_text == Actual_text:
            print("Expected text and Actual text of file uploaded successfully are equal")
        else:
            print("Expected text and Actual text of file uploaded successfully are not equal")

        # delete button
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_delete_buttons_in_attachments_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_delete_buttons_in_attachments))
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_on_delete_buttons_in_attachments_locator).click().perform()
