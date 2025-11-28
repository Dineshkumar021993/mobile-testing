import pyautogui
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import NoSuchElementException, TimeoutException, StaleElementReferenceException, \
    ElementNotInteractableException, ElementClickInterceptedException
import time
from selenium.webdriver import Keys
from selenium.webdriver.common.action_chains import ActionChains
from pynput.keyboard import Key, Controller


# def keep_screen_active():
#     while True:
#         # Move the mouse cursor a small distance to prevent the screen from turning off
#         pyautogui.moveRel(1, 1)
#         time.sleep(60)  # Move the cursor every 60 seconds (adjust as needed)


class LoginPageAndMainpage:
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


class sundry_creditors_main_page:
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
            By.XPATH, '//div[normalize-space(text())="Sundry Creditors"]')
        self.click_on_preferences = (By.XPATH, '//span[normalize-space(text())="Preferences"]')
        self.alias_check_box_click = (
            By.XPATH, '(//label[normalize-space(text())="Provide Alias"]//parent::div//child::div)[3]')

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

    def select_sundry_creditors_under_group(self):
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


class stock_item_main_page:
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
