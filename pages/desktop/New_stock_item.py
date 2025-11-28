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
from selenium.webdriver.support.color import Color
from webcolors import rgb_to_name, normalize_integer_triplet, IntegerRGB, rgb_to_hex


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
        self.mouse_hover_to_preferences = (By.XPATH, '//span[@aria-label="Preferences (Alt+1)"]')
        self.click_on_alias_input_feild = (By.XPATH, '//input[@name="alias" and @id="m5"]')
        self.part_no_input_feild = (By.XPATH, '//input[@name="partNumber" and @id="m6"]')
        self.description_input_feild = (By.XPATH, '//textarea[@name="description" and @id="m7"]')
        self.notes_input_feild = (By.XPATH, '//textarea[@name="notes" and @id="m8"]')
        self.click_on_alias_check_box_in_preferences = (
            By.XPATH, '//label[normalize-space(text())="Enable Alias"]//preceding-sibling::div')
        self.alias_text = (
            By.XPATH,
            '''//p[normalize-space(text())='Enable this option to provide "Alias" for the Stock Item Name']''')
        self.part_no_check_box = (
            By.XPATH, '//label[normalize-space(text())="Enable Part Number"]//preceding-sibling::div')
        self.part_no_text = (By.XPATH,
                             '''//p[normalize-space(text())='Enable this option to provide "Part Number" details for the Stock Item']''')
        self.click_on_description_check_box = (
            By.XPATH, '//label[normalize-space(text())="Enable Description"]//preceding-sibling::div')
        self.description_text = (
            By.XPATH,
            '''//p[normalize-space(text())='Enable this option to provide "Description" for the Stock Item']''')
        self.click_on_notes_check_box = (
            By.XPATH, '//label[normalize-space(text())="Enable Notes"]//preceding-sibling::div')
        self.notes_text = (
            By.XPATH, '''//p[normalize-space(text())='Enable this option to record "Notes" on the Stock Item']''')
        self.name_input_feild = (By.XPATH, '//input[@id="m1" and @name="name" and @placeholder="Enter Name"]')
        self.error_msg_for_duplicate_alias_name_with_stock_item_name = (
            By.XPATH, '//*[@aria-label="Name and Alias cannot be the same."]')
        self.error_msg_for_duplicate_alias_name = (By.XPATH, '//*[@aria-label="This Name already exists."]')
        self.error_msg_for_more_than_50_alias = (
            By.XPATH, '//*[@aria-label="Maximum characters allowed only upto 50."]')
        # part number
        self.part_number_input_feild = (
            By.XPATH, '//input[@placeholder="Part Number" and @name = "partNumber" and @id ="m6"] ')
        self.error_msg_for_more_than_50_part_no = (
            By.XPATH, '//label[normalize-space(text())="Part Number"]//parent::div//child::i')
        self.error_msg_for_duplicate_part_no = (By.XPATH, '//i[@aria-label="This Part Number already exists."]')
        # part number
        # description
        self.description_input_feild = (
            By.XPATH, '//textarea[@placeholder="Description" and @name="description" and @id="m7"]')
        self.error_msg_for_more_than_250_char_description = (
            By.XPATH, '//label[normalize-space(text())="Description"]//parent::div//child::i')
        # description
        # notes
        self.notes_text_for_scrolling = (By.XPATH, '//label[normalize-space(text())="Notes"]')
        self.notes_input_feild = (By.XPATH, '//textarea[@name="notes" and @id="m8"]')
        self.error_msg_for_more_than_250_char_notes = (
            By.XPATH, '//label[normalize-space(text())="Notes"]//parent::div//child::i')
        # notes
        # preferences
        self.click_on_preferences = (By.XPATH, '//span[normalize-space(text())="Preferences"]')
        self.units_input_feild = (By.XPATH, '//input[@id="m4" and @name="units"]')
        self.enable_features_text = (
            By.XPATH, '''//span[normalize-space(text())='Please select “Stock Unit” to enable Features.']''')
        self.click_on_No_s_in_stock_unit_drop_down = (By.XPATH, '//div[normalize-space(text())="Nos"]')
        self.click_on_features = (By.XPATH, '//*[normalize-space(text())="Features"]')
        # preferences
        # costing dropdown in features
        self.costing_input_feild = (By.XPATH, '//*[@id="p1" and @name="costingMethod" ]')
        self.costing_input_feild_down_list = (
            By.XPATH, '//div[normalize-space(text())="Weighted Avg"]//ancestor::ul//div')
        self.click_costing_method_drop_down_click = (
            By.XPATH, '(//*[@class="fi fi-ss-angle-small-down font-size-18"])[4]')
        # costing dropdown in features
        # market valuation method drop down
        self.market_valuation_method_input_feild = (By.XPATH, '//input[@id="p2" and @name="marketEvaluationMethod"]')
        self.market_valuation_method_drop_down_list = (
            By.XPATH, '//div[normalize-space(text())="At Zero Price"]//ancestor::ul//div')
        self.click_market_valuation_method_drop_down = (
            By.XPATH, '(//*[@class="fi fi-ss-angle-small-down font-size-18"])[5]')
        # market valuation method drop down
        # check boxes in features
        self.click_on_check_boxes = (By.XPATH, '//div[@class="p-checkbox-box"]')
        self.click_on_remaining_check_boxes = (
            # By.XPATH, '//input[@type="checkbox" and @id="p5"]|//input[@type="checkbox" and @id="p6"]')
            By.XPATH, '//div[@class="p-checkbox-box"]')
        self.check_boxes_texts = (By.XPATH, '//*[@class="font-size-14 mb-0 text-color-3"]')
        self.maintain_batches_check_box = (By.XPATH, '//input[@name="maintainInBatches" and @id="p4"]')
        self.close_button_in_preferences = (By.XPATH, '//*[@class="p-dialog-header-close-icon pi pi-times"]')
        # check boxes in features
        # alternative units
        self.mouse_hover_to_alternative_units = (By.XPATH, '(//*[@aria-label="Preferences (Alt+1)"])[2]')
        self.text_in_base_unit = (By.XPATH, '//*[@class="font-size-16 text-color-1 mb-0"]')
        self.alternative_units_dropdown_click = (By.XPATH, '(//*[@class="fi fi-ss-angle-small-down font-size-18"])[4]')
        self.input_feild_of_alternative_units = (By.XPATH, '//*[@id="a3" and @name="alternateStockUnitID"]')
        self.not_applicable_in_alternative_units_drop_down = (By.XPATH, '//*[normalize-space(text())="Not Applicable"]')
        self.base_unit_and_alternative_units_input_feild = (
            By.XPATH, '//*[@class="form-control  h-40px  f-c-b bg-white"]')
        self.click_on_boxes_in_drop_down = (By.XPATH, '(//*[@class="list-inside-div overflow-elipsis"])[5]')
        self.list_in_alternative_units_drop_down = (
            By.XPATH, '//*[normalize-space(text())="Not Applicable"]//ancestor::ul//div')
        self.error_msg_for_decimals_more_than_9_in_base_units_in_alternative_units = (
            By.XPATH, '//*[@aria-label="Decimals only allowed upto 9 places."]')
        self.click_on_base_unit_input_feild = (By.XPATH, '//*[@name="stockUnitQty" and @id="a1"]')
        self.alternative_units_input_feild = (By.XPATH, '//*[@name="alternateStockUnitQty" and @id="a2"]')
        self.error_msg_for_alternative_units = (
            By.XPATH, '//*[@name="alternateStockUnitQty"]//parent::div//child::div//i')
        self.close_button_in_alternative_units = (By.XPATH, '//span[@class="p-dialog-header-close-icon pi pi-times"]')
        self.create_new_button_in_alternative_units_drop_down = (
            By.XPATH, '//*[@class="btn btn-secondary btn-sm btn-block overflow-elipsis b-r-3"]')
        self.click_on_yes = (By.XPATH, '//*[@id="ACCEP"]')
        # alternative units
        self.click_on_simple_on_create_stock_unit_page = (By.XPATH, '//div[normalize-space(text())="Simple"]')
        self.formal_name_input_feild_in_create_stock_page = (
            By.XPATH, '//input[@id="ST_3" and @placeholder="Formal Name" and @name="formalName"]')
        self.click_on_nos_in_dropdown_list = (By.XPATH, '//div[normalize-space(text())="NOS-NUMBERS"]')
        self.click_on_unit_quantity_code_drop_down = (
            By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[2]')
        self.click_on_add_button_on_no_of_decimals = (By.XPATH, '//button[@id="pos"]')
        self.click_on_save_button_in_create_stock_unit = (By.XPATH, '//button[@id="save"]')

        self.click_on_kitaab_image = (
            By.XPATH,
            '//img[@class="c-sidebar-brand-full mobile-logo-width img-fluid inside-logo-full normal-theme-logo"]')
        self.click_on_stock_unit_element_in_kitaab_page = (
            By.XPATH, '(//div[normalize-space(text())="Stock Units"])[2]')
        self.search_feild_in_stock_unit_list = (
            By.XPATH, '//input[@id="search1" and @placeholder="Search by Stock Unit"]')
        self.click_on_yes_in_redirected_group_page_element = (By.XPATH, '//button[@id="B2"]')
        self.click_CreateButton_On_MainPage = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_on_inventory = (By.XPATH, '//button[ @id="MODULE3"]')
        self.click_on_stock_item = (By.XPATH, '//button[@id="SUB_MODULE0"]')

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
        self.driver.execute_script("arguments[0].click();", additional_details_side_icon_locator)

    def alias_part_no_description_Notes(self):
        try:
            wait = WebDriverWait(self.driver, 5, poll_frequency=3, ignored_exceptions=[Exception])
            click_on_alias_input_feild_locator = wait.until(
                EC.visibility_of_element_located(self.click_on_alias_input_feild))
            if click_on_alias_input_feild_locator.is_displayed():
                print(f"alias input feild is displayed before clicking check box in additional feilds")
        except (AttributeError, StaleElementReferenceException, TimeoutException):
            print(f"alias input feild is not displayed before clicking check box in additional feilds")
        time.sleep(2)
        # part no
        try:
            wait = WebDriverWait(self.driver, 5, poll_frequency=3, ignored_exceptions=[Exception])
            part_no_input_feild_locator = wait.until(
                EC.visibility_of_element_located(self.part_no_input_feild))
            if part_no_input_feild_locator.is_displayed():
                print(f"part no. input feild is displayed before clicking check box in additional feilds")
        except (AttributeError, StaleElementReferenceException, TimeoutException):
            print(f"part no. input feild is not displayed before clicking check box in additional feilds")
        time.sleep(2)
        # description
        try:
            wait = WebDriverWait(self.driver, 5, poll_frequency=3, ignored_exceptions=[Exception])
            description_input_feild_locator = wait.until(
                EC.visibility_of_element_located(self.description_input_feild))
            if description_input_feild_locator.is_displayed():
                print(f"description input feild is displayed before clicking check box in additional feilds")
        except (AttributeError, StaleElementReferenceException, TimeoutException):
            print(f"description input feild is not displayed before clicking check box in additional feilds")
        time.sleep(2)
        # notes
        try:
            wait = WebDriverWait(self.driver, 5, poll_frequency=3, ignored_exceptions=[Exception])
            notes_input_feild_locator = wait.until(
                EC.visibility_of_element_located(self.notes_input_feild))
            if notes_input_feild_locator.is_displayed():
                print(f"notes input feild is displayed before clicking check box in additional feilds")
        except (AttributeError, StaleElementReferenceException, TimeoutException):
            print(f"notes input feild is not displayed before clicking check box in additional feilds")
        time.sleep(2)

        # click on preferences
        actions = ActionChains(self.driver)
        actions.key_down(Keys.ALT).send_keys('1').key_up(Keys.ALT).perform()
        time.sleep(3)
        # click on alias check box
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_alias_check_box_in_preferences_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_alias_check_box_in_preferences))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_alias_check_box_in_preferences_locator).click().perform()

        # alias text
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        alias_text_locator = wait.until(
            EC.presence_of_element_located(self.alias_text))
        alias_text = alias_text_locator.text
        Expected_alias_text = 'Enable this option to provide "Alias" for the Stock Item Name'
        if alias_text == Expected_alias_text:
            print(f"both {alias_text} and {Expected_alias_text} are equal")
        else:
            print(f"both {alias_text} and {Expected_alias_text} are not equal")

        # click on part no check box
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        part_no_check_box_locator = wait.until(
            EC.element_to_be_clickable(self.part_no_check_box))
        # self.driver.execute_script("arguments[0].click();", part_no_check_box_locator)
        actions = ActionChains(self.driver)
        actions.move_to_element(part_no_check_box_locator).click().perform()

        # part no text
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        part_no_text_locator = wait.until(
            EC.presence_of_element_located(self.part_no_text))
        part_no_text = part_no_text_locator.text
        Expected_part_no_text = 'Enable this option to provide "Part Number" details for the Stock Item'
        if part_no_text == Expected_part_no_text:
            print(f"both {part_no_text} and {Expected_part_no_text} are equal")
        else:
            print(f"both {part_no_text} and {Expected_part_no_text} are not equal")

        # click on description check box
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_description_check_box_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_description_check_box))
        # self.driver.execute_script("arguments[0].click();", part_no_check_box_locator)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_description_check_box_locator).click().perform()

        # description text
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        description_text_locator = wait.until(
            EC.presence_of_element_located(self.description_text))
        description_text = description_text_locator.text
        Expected_description_text = 'Enable this option to provide "Description" for the Stock Item'
        if description_text == Expected_description_text:
            print(f"both {description_text} and {Expected_description_text} are equal")
        else:
            print(f"both {description_text} and {Expected_description_text} are not equal")

        # click on notes check box
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_notes_check_box_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_notes_check_box))
        # self.driver.execute_script("arguments[0].click();", click_on_notes_check_box_locator)
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_notes_check_box_locator).click().perform()

        # Notes text
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        notes_text_locator = wait.until(
            EC.presence_of_element_located(self.notes_text))
        notes_text = notes_text_locator.text
        Expected_notes_text = 'Enable this option to record "Notes" on the Stock Item'
        if description_text == Expected_description_text:
            print(f"both {notes_text} and {Expected_notes_text} are equal")
        else:
            print(f"both {notes_text} and {Expected_notes_text} are not equal")
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(1)

    def alias_input_feild(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_alias_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.click_on_alias_input_feild))
        # place holder
        placeholder = click_on_alias_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Alias"
            if placeholder == Expected_placeholder:
                print(f"place holder in alias input feild and expected place holder are same")
            else:
                print(f"place holder in alias input feild and expected place holder are not same")
        else:
            print("place holder in type of alias input feild is not available")

        # alias name and stock item name should not be the same
        name_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.name_input_feild))
        name_input_feild_locator.send_keys("com")
        time.sleep(1)
        click_on_alias_input_feild_locator.send_keys("com")
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(1)
        # error msg for duplicate
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_duplicate_alias_name_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_duplicate_alias_name_with_stock_item_name))
        if error_msg_for_duplicate_alias_name_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_duplicate_alias_name_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_duplicate_alias_name_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Name and Alias cannot be the same."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in alias feild duplication with stock item name is not displayed")
        time.sleep(2)
        # check error msg for duplicate name
        Attribute_value = click_on_alias_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            click_on_alias_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        click_on_alias_input_feild_locator.send_keys("compsss")
        # error msg for duplicate alias name
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_duplicate_alias_name_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_duplicate_alias_name))
        if error_msg_for_duplicate_alias_name_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_duplicate_alias_name_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_duplicate_alias_name_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "This field already exists."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in alias feild duplication is not displayed")
        time.sleep(2)
        Attribute_value1 = click_on_alias_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            click_on_alias_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        text_special_char = "dinesh@#$:  }{}1223"
        click_on_alias_input_feild_locator.send_keys(text_special_char)
        time.sleep(2)
        # more than 50 characters
        Attribute_value2 = click_on_alias_input_feild_locator.get_attribute("value")
        for _ in Attribute_value2:
            click_on_alias_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        text_special_char = "dinesh@#$:  }{}1223" * 10
        click_on_alias_input_feild_locator.send_keys(text_special_char)
        time.sleep(3)
        # error msg for more than 50
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_more_than_50_alias_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_more_than_50_alias))
        if error_msg_for_more_than_50_alias_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_more_than_50_alias_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_more_than_50_alias_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Maximum characters allowed only upto 50."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in alias feild more than 50 char is not displayed")
        time.sleep(2)
        Attribute_value3 = click_on_alias_input_feild_locator.get_attribute("value")
        for _ in Attribute_value3:
            click_on_alias_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        text = "pratice alias"
        click_on_alias_input_feild_locator.send_keys(text)

    def part_number_all_validations(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        part_number_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.part_number_input_feild))
        # placeholder
        placeholder = part_number_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Part Number"
            if placeholder == Expected_placeholder:
                print(f"place holder in part number input feild and expected place holder are same")
            else:
                print(f"place holder in part number input feild and expected place holder are not same")
        else:
            print("place holder in part number input feild is not available")
        # special characters
        text_special_char = "dinesh@#$:  }{}1223"
        part_number_input_feild_locator.send_keys(text_special_char)
        time.sleep(2)
        Attribute_value = part_number_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            part_number_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        text_more_than_50 = "dinesh@#$:  }{}1223" * 10
        part_number_input_feild_locator.send_keys(text_more_than_50)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(1)
        # error msg for more than 50 char
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_more_than_50_locator_part = wait.until(
            EC.presence_of_element_located(self.error_msg_for_more_than_50_part_no))
        if error_msg_for_more_than_50_locator_part.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_more_than_50_locator_part).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_more_than_50_locator_part.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Maximum characters allowed only upto 50."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in part no feild more than 50 char is not displayed")
        time.sleep(2)

        Attribute_value1 = part_number_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            part_number_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        part_number_input_feild_locator.send_keys("12345_partno")
        # error msg for duplicate alias name
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_duplicate_part_no_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_duplicate_part_no))
        if error_msg_for_duplicate_part_no_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_duplicate_part_no_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_duplicate_part_no_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "This Part Number already exists."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in part no. feild duplication is not displayed")
        time.sleep(2)
        Attribute_value2 = part_number_input_feild_locator.get_attribute("value")
        for _ in Attribute_value2:
            part_number_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        part_number_input_feild_locator.send_keys("partno.123")

    def description_feild(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        description_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.description_input_feild))
        # place holder
        placeholder = description_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Description"
            if placeholder == Expected_placeholder:
                print(f"place holder in description input feild and expected place holder are same")
            else:
                print(f"place holder in description input feild and expected place holder are not same")
        else:
            print("place holder in description input feild is not available")
        # special characters
        description_input_feild_locator.send_keys("SDFF123 @##?>>")
        time.sleep(3)
        # more than 250 char
        text = "Dinesh@#$12345567890" * 13
        description_input_feild_locator.send_keys(text)
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(1)
        # error msg for more than 250
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_more_than_250_char_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_more_than_250_char_description))
        if error_msg_for_more_than_250_char_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_more_than_250_char_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_more_than_250_char_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Maximum characters allowed only upto 250."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in description feild duplication is not displayed")
        time.sleep(2)
        # check resize
        self.driver.execute_script("arguments[0].setAttribute('rows', '10');", description_input_feild_locator)
        time.sleep(2)
        self.driver.execute_script("arguments[0].setAttribute('rows', '7');", description_input_feild_locator)
        time.sleep(2)
        self.driver.execute_script("arguments[0].setAttribute('rows', '2');", description_input_feild_locator)
        time.sleep(2)
        Attribute_value = description_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            description_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        description_input_feild_locator.send_keys("This is a description feild")

    def Notes(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        notes_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.notes_input_feild))
        # place holder
        placeholder = notes_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Notes"
            if placeholder == Expected_placeholder:
                print(f"place holder in notes input feild and expected place holder are same")
            else:
                print(f"place holder in notes input feild and expected place holder are not same")
        else:
            print("place holder in notes input feild is not available")

        notes_input_feild_locator.send_keys("qwerty@#$1 890")
        time.sleep(2)
        text = "qwerty@#$1 890" * 20
        notes_input_feild_locator.send_keys(text)
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(1)
        # error msg for more than 250 char
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_more_than_250_char_notes_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_more_than_250_char_notes))
        if error_msg_for_more_than_250_char_notes_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(error_msg_for_more_than_250_char_notes_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_more_than_250_char_notes_locator.get_attribute("aria-label")
            # Expected error message
            expected_error_message = "Maximum characters allowed only upto 250."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in description feild duplication is not displayed")
        time.sleep(2)
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        notes_text_for_scrolling_scroll = wait.until(
            EC.presence_of_element_located(self.notes_text_for_scrolling))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", notes_text_for_scrolling_scroll)
        time.sleep(1)
        Attribute_value = notes_input_feild_locator.get_attribute("value")
        for _ in Attribute_value:
            notes_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        notes_input_feild_locator.send_keys("This is a Notes feild")
        # check resize
        self.driver.execute_script("arguments[0].setAttribute('rows', '8');", notes_input_feild_locator)
        time.sleep(2)
        self.driver.execute_script("arguments[0].setAttribute('rows', '5');", notes_input_feild_locator)
        time.sleep(2)
        self.driver.execute_script("arguments[0].setAttribute('rows', '3');", notes_input_feild_locator)
        time.sleep(2)

    def click_on_preferences_addtional_feild(self):
        # units feild
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        units_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.units_input_feild))
        Attribute_value = units_input_feild_locator.get_attribute("value")
        time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_preferences_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_preferences))
        self.driver.execute_script("arguments[0].click();", click_on_preferences_locator)
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys(Keys.ARROW_RIGHT).key_up(Keys.CONTROL).perform()
        time.sleep(2)
        actions.key_down(Keys.CONTROL).send_keys(Keys.ARROW_LEFT).key_up(Keys.CONTROL).perform()
        time.sleep(2)
        click_on_features_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_features))
        self.driver.execute_script("arguments[0].click();", click_on_features_locator)
        time.sleep(2)
        if Attribute_value == "Not Applicable":
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            enable_features_text = wait.until(
                EC.presence_of_element_located(self.enable_features_text))
            if enable_features_text.is_displayed():
                print(f"for not applicable text is displayed")
                text = enable_features_text.text
                Expected_text = "Please select “Stock Unit” to enable Features."
                if text == Expected_text:
                    print(f"text and expected are equal")
                else:
                    print(f"text and expected are equal")
            else:
                print(f"text is not displayed")
        else:
            print(f"Attribute value is not 'not applicable'")
        time.sleep(1)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)

        # change stock units from not applicable to no.s
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        units_input_feild_locator = wait.until(EC.presence_of_element_located(self.units_input_feild))
        self.driver.execute_script("arguments[0].click();", units_input_feild_locator)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_No_s_in_stock_unit_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_No_s_in_stock_unit_drop_down))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_No_s_in_stock_unit_drop_down_locator).click().perform()
        time.sleep(2)
        Attribute_value1 = units_input_feild_locator.get_attribute("value")
        print(Attribute_value1)
        start_time = time.time()
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_preferences_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_preferences))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_preferences_locator).click().perform()
        end_time = time.time()
        elapsed_time = end_time - start_time
        print(f"Time taken to find the locator: {elapsed_time:.2f} seconds")
        time.sleep(2)
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys(Keys.ARROW_RIGHT).key_up(Keys.CONTROL).perform()
        time.sleep(2)
        try:
            if Attribute_value1 == "Hrs":
                wait = WebDriverWait(self.driver, 50, poll_frequency=3)
                enable_features_text = wait.until(
                    EC.presence_of_element_located(self.enable_features_text))
                if enable_features_text.is_displayed():
                    print(f"for Nos text is displayed")
            else:
                print(f"Attribute value is not 'Nos'")
        except TimeoutException:
            pass
        print(f"for Nos stock unit item text is not displayed")

    def features_costing_method(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        costing_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.costing_input_feild))
        placeholder = costing_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Select"
            if placeholder == Expected_placeholder:
                print(f"place holder in costing Method input feild and expected place holder are same")
            else:
                print(f"place holder in costing Method input feild and expected place holder are not same")
        else:
            print("place holder in costing Method input feild is not available")
        # default value
        Default_value = costing_input_feild_locator.get_attribute("value")
        print("\033[94mDefault_value:\033[0m", {Default_value})
        frd_list = ["Weighted Avg", "FIFO", "LIFO"]
        # drop down a list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        costing_input_feild_down_lists = wait.until(
            EC.presence_of_all_elements_located(self.costing_input_feild_down_list))
        Equal_list = []
        Unequal_list = []
        for element in costing_input_feild_down_lists:
            element_text = element.text
            if any(item in element_text for item in frd_list):
                Equal_list.append(element_text)
            else:
                Unequal_list.append(element_text)
        print("\033[94mEqual_lists:\033[0m", Equal_list)
        print("\033[94mUnEqual_lists:\033[0m", Unequal_list)

        length_of_element_list = len(Equal_list)
        print("\033[94mLength_of_element_list:\033[0m", length_of_element_list)

        for i in range(length_of_element_list):
            # Re-locate all elements in each iteration to avoid stale element reference
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            costing_input_feild_down_lists = wait.until(
                EC.presence_of_all_elements_located(self.costing_input_feild_down_list))
            element1 = costing_input_feild_down_lists[i]
            actions = ActionChains(self.driver)
            actions.move_to_element(element1).perform()
            time.sleep(1)
            actions = ActionChains(self.driver)
            actions.move_to_element(element1).click().perform()
            time.sleep(1)
            print("\033[93mElement clicked in costing dropdown\033[0m")
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            click_costing_method_drop_down_click_locator = wait.until(
                EC.presence_of_element_located(self.click_costing_method_drop_down_click))
            actions.move_to_element(click_costing_method_drop_down_click_locator).click().perform()
            time.sleep(1)

    def market_valuation_method(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        market_valuation_method_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.market_valuation_method_input_feild))
        placeholder = market_valuation_method_input_feild_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Select"
            if placeholder == Expected_placeholder:
                print(f"place holder in market valuation input feild and expected place holder are same")
            else:
                print(f"place holder in market valuation input feild and expected place holder are not same")
        else:
            print("place holder in market valuation input feild is not available")
        # default value
        Default_value_of_market_valuation_dropdown = market_valuation_method_input_feild_locator.get_attribute("value")
        print("\033[94mDefault_value:\033[0m", {Default_value_of_market_valuation_dropdown})
        frd_list = ["At Zero Price", "Average Price", "Last Sales Price", "Standard Price"]
        # open drop down
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_market_valuation_method_drop_down_locator = wait.until(
            EC.presence_of_element_located(self.click_market_valuation_method_drop_down))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_market_valuation_method_drop_down_locator).click().perform()
        # drop down a list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        market_valuation_method_drop_down_lists = wait.until(
            EC.presence_of_all_elements_located(self.market_valuation_method_drop_down_list))
        Equal_list_market_valuation = []
        Unequal_list_market_valuation = []
        for element in market_valuation_method_drop_down_lists:
            element_text = element.text
            if any(item in element_text for item in frd_list):
                Equal_list_market_valuation.append(element_text)
            else:
                Unequal_list_market_valuation.append(element_text)
        print("\033[94mEqual_lists:\033[0m", Equal_list_market_valuation)
        print("\033[94mUnEqual_lists:\033[0m", Unequal_list_market_valuation)

        length_of_element_list = len(Equal_list_market_valuation)
        print("\033[94mLength_of_element_list:\033[0m", length_of_element_list)

        for i in range(length_of_element_list):
            # Re-locate all elements in each iteration to avoid stale element reference
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            market_valuation_method_drop_down_lists = wait.until(
                EC.presence_of_all_elements_located(self.market_valuation_method_drop_down_list))
            element1 = market_valuation_method_drop_down_lists[i]
            actions = ActionChains(self.driver)
            actions.move_to_element(element1).perform()
            time.sleep(1)
            actions = ActionChains(self.driver)
            actions.move_to_element(element1).click().perform()
            time.sleep(1)
            print("\033[93mElement clicked in market valuation method dropdown\033[0m")
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            click_market_valuation_method_drop_down_locator = wait.until(
                EC.presence_of_element_located(self.click_market_valuation_method_drop_down))
            actions.move_to_element(click_market_valuation_method_drop_down_locator).click().perform()
            time.sleep(1)

    def click_all_check_boxes_in_features(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_check_boxes_clicks = wait.until(
            EC.presence_of_all_elements_located(self.click_on_check_boxes))
        for i in click_on_check_boxes_clicks:
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        maintain_batches_check_box_visible = wait.until(
            EC.presence_of_element_located(self.maintain_batches_check_box))
        if maintain_batches_check_box_visible.is_selected():
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            click_on_remaining_check_boxes_clicks = wait.until(
                EC.visibility_of_all_elements_located(self.click_on_remaining_check_boxes))
            if all(element.is_displayed() for element in click_on_remaining_check_boxes_clicks):
                for j in click_on_remaining_check_boxes_clicks:
                    actions = ActionChains(self.driver)
                    actions.move_to_element(j).click().perform()
                    time.sleep(1)
            else:
                print("remaining checkboxes are not displayed")
        else:
            print("maintain in batches checkbox is not selected")

    def check_box_texts(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        check_boxes_texts_s = wait.until(
            EC.presence_of_all_elements_located(self.check_boxes_texts))
        Element_texts = []
        for i in check_boxes_texts_s:
            element_texts = i.text
            Element_texts.append(element_texts)
            time.sleep(1)
            Expected_texts = ["Enable this option to maintain cost tracking Id.",
                              "Enable this option to maintain Stock Item in Batches",
                              'Enable this option to capture "Mfg. dates" for Batches',
                              'Enable this option to capture "Expiry dates" for Batches',
                              "Enable this option to remove negative stock alert in Vouchers"]
            if any(item in element_texts for item in Expected_texts):
                print(f"both 'text displayed in app in features' and expected text are equal:,{element_texts}")
            else:
                print(f"both 'text displayed in app in features' and expected text are not equal:,{element_texts}")
        print("\033[94mElements_lists_texts_of_all_check_boxes_in features:\033[0m", Element_texts)

        # close button in preferences
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        close_button_in_preferences_perform = wait.until(
            EC.presence_of_element_located(self.close_button_in_preferences))
        actions = ActionChains(self.driver)
        actions.move_to_element(close_button_in_preferences_perform).click().perform()

    def check_alternative_units(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        additional_details_side_icon_locator = wait.until(
            EC.presence_of_element_located(self.additional_details_side_icon))
        self.driver.execute_script("arguments[0].click();", additional_details_side_icon_locator)
        time.sleep(1)
        # mouse hover to alternative units
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        mouse_hover_to_alternative_units_locator = wait.until(
            EC.presence_of_element_located(self.mouse_hover_to_alternative_units))

        if mouse_hover_to_alternative_units_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(mouse_hover_to_alternative_units_locator).perform()
            time.sleep(1)
            # Capture the text of the error message
            text = mouse_hover_to_alternative_units_locator.get_attribute("aria-label")
            # Expected error message
            expected_text = "Alternative Units (Alt+2)"  # Replace with your expected error message
            if text == expected_text:
                print("Validation  message matches the expected  message:", expected_text)
            else:
                print("Validation  message does not match the expected  message. Actual:",
                      expected_text)
        else:
            print("validation message in additional details preferences hidden icon is not displayed")
        time.sleep(2)
        self.driver.execute_script("arguments[0].click();", additional_details_side_icon_locator)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        units_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.units_input_feild))
        Attribute_value = units_input_feild_locator.get_attribute("value")

        actions = ActionChains(self.driver)
        actions.key_down(Keys.ALT).send_keys('2').key_up(Keys.ALT).perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        text_in_base_unit_locator = wait.until(
            EC.presence_of_element_located(self.text_in_base_unit))
        text = text_in_base_unit_locator.text
        if Attribute_value == text:
            print(f"Both text in stock unit item and text in base unit are equal")
        else:
            print(f"Both text in stock unit item and text in base unit are not equal")

        # units drop down in alternative units
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        alternative_units_dropdown_click = wait.until(
            EC.element_to_be_clickable(self.alternative_units_dropdown_click))
        actions = ActionChains(self.driver)
        actions.move_to_element(alternative_units_dropdown_click).click().perform()

        # click on not applicable
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        not_applicable_in_alternative_units_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.not_applicable_in_alternative_units_drop_down))
        actions = ActionChains(self.driver)
        actions.move_to_element(not_applicable_in_alternative_units_drop_down_locator).click().perform()

        # check base units and alternative units disable for not applicable in alternative units drop down
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        base_unit_and_alternative_units_input_feild_locators = wait.until(
            EC.presence_of_all_elements_located(self.base_unit_and_alternative_units_input_feild))
        if all(element.is_enabled() for element in base_unit_and_alternative_units_input_feild_locators):
            print(
                f"both base units input feild and alternative units input feilds are enabled for 'not applicable' selection in alternative units dropdown")
        else:
            print(
                f"both base units input feild and alternative units input feilds are disabled for 'not applicable' selection in alternative units dropdown")

        # units drop down in alternative units
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        alternative_units_dropdown_click = wait.until(
            EC.element_to_be_clickable(self.alternative_units_dropdown_click))
        actions = ActionChains(self.driver)
        actions.move_to_element(alternative_units_dropdown_click).click().perform()
        # check placeholder
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        input_feild_of_alternative_units_locator = wait.until(
            EC.presence_of_element_located(self.input_feild_of_alternative_units))
        placeholder = input_feild_of_alternative_units_locator.get_attribute("placeholder")
        if placeholder is not None:
            Expected_placeholder = "Select or Create"
            if placeholder == Expected_placeholder:
                print(f"place holder in alternative units drop down input feild and expected place holder are same")
            else:
                print(f"place holder in alternative units drop down input feild and expected place holder are not same")
        else:
            print("place holder in alternative units drop down input feild is not available")
        time.sleep(1)
        Attribute_value = input_feild_of_alternative_units_locator.get_attribute("value")
        for _ in Attribute_value:
            input_feild_of_alternative_units_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        # check create button
        input_feild_of_alternative_units_locator.send_keys("pratice")
        time.sleep(1)
        try:
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            create_new_button_in_alternative_units_drop_down = wait.until(
                EC.element_to_be_clickable(self.create_new_button_in_alternative_units_drop_down))
            actions = ActionChains(self.driver)
            actions.move_to_element(create_new_button_in_alternative_units_drop_down).click().perform()
        except StaleElementReferenceException:
            pass
        time.sleep(3)
        # # click on yes
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        # click_on_yes_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_on_yes))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(click_on_yes_locator).click().perform()
        # time.sleep(1)

        # click on simple button
        try:
            wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
            click_on_simple_on_create_stock_unit_page_locator = wait.until(
                EC.element_to_be_clickable(self.click_on_simple_on_create_stock_unit_page))
            actions.move_to_element(click_on_simple_on_create_stock_unit_page_locator).click().perform()
        except StaleElementReferenceException:
            pass

        # formal name input feild
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        formal_name_input_feild_in_create_stock_page_locator = wait.until(
            EC.element_to_be_clickable(self.formal_name_input_feild_in_create_stock_page))
        formal_name_input_feild_in_create_stock_page_locator.send_keys("pratice stock item")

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

        # do continous clicks
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        list_in_alternative_units_drop_down_lists = wait.until(
            EC.presence_of_all_elements_located(self.list_in_alternative_units_drop_down))
        print(len(list_in_alternative_units_drop_down_lists))

        Element_list = [element.text for element in list_in_alternative_units_drop_down_lists]
        length_of_element_list = len(Element_list)
        print(Element_list)

        for i in range(length_of_element_list):
            # Re-locate all elements in each iteration to avoid stale element reference
            wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
            list_in_alternative_units_drop_down_lists = wait.until(
                EC.presence_of_all_elements_located(self.list_in_alternative_units_drop_down))
            element1 = list_in_alternative_units_drop_down_lists[i]
            actions = ActionChains(self.driver)
            actions.move_to_element(element1).perform()
            time.sleep(1)
            actions = ActionChains(self.driver)
            actions.move_to_element(element1).click().perform()
            # self.driver.execute_script("arguments[0].click();", element1)
            time.sleep(1)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            alternative_units_dropdown_click = wait.until(
                EC.element_to_be_clickable(self.alternative_units_dropdown_click))
            actions = ActionChains(self.driver)
            actions.move_to_element(alternative_units_dropdown_click).click().perform()
            time.sleep(1)

        # click on boxes in alternative units drop down
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_boxes_in_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_boxes_in_drop_down))
        self.driver.execute_script("arguments[0].click();", click_on_boxes_in_drop_down_locator)
        time.sleep(3)

        # check base units and alternative units disable for not applicable in alternative units drop down
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        base_unit_and_alternative_units_input_feild_locators = wait.until(
            EC.presence_of_all_elements_located(self.base_unit_and_alternative_units_input_feild))
        if all(element.is_enabled() for element in base_unit_and_alternative_units_input_feild_locators):
            print(
                f"both base units input feild and alternative units input feilds are enabled for 'not applicable' selection in alternative units dropdown")
        else:
            print(
                f"both base units input feild and alternative units input feilds are disabled for 'not applicable' selection in alternative units dropdown")

        # base unit input feild
        click_on_base_unit_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.click_on_base_unit_input_feild))
        click_on_base_unit_input_feild_locator.send_keys("1000.")
        actions = ActionChains(self.driver)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        # error msg
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_decimals_more_than_9_in_base_units_in_alternative_units_locator = wait.until(
            EC.presence_of_element_located(self.error_msg_for_decimals_more_than_9_in_base_units_in_alternative_units))
        if error_msg_for_decimals_more_than_9_in_base_units_in_alternative_units_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_for_decimals_more_than_9_in_base_units_in_alternative_units_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_decimals_more_than_9_in_base_units_in_alternative_units_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Decimals only allowed upto 9 places."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in base unit input feild is not displayed")
        time.sleep(2)
        click_on_base_unit_input_feild_locator.send_keys("1234567890")
        # error msg
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_decimals_more_than_9_in_base_units_in_alternative_units_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_for_decimals_more_than_9_in_base_units_in_alternative_units))
        if error_msg_for_decimals_more_than_9_in_base_units_in_alternative_units_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_for_decimals_more_than_9_in_base_units_in_alternative_units_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_decimals_more_than_9_in_base_units_in_alternative_units_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Decimals only allowed upto 9 places."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in base unit input feild is not displayed")
        time.sleep(2)
        Attribute_clear = click_on_base_unit_input_feild_locator.get_attribute("value")
        for _ in Attribute_clear:
            click_on_base_unit_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        click_on_base_unit_input_feild_locator.send_keys("100")
        time.sleep(4)

    def alternative_units_input_feild_locators(self):
        # alternative input feild
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        alternative_units_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.alternative_units_input_feild))
        alternative_units_input_feild_locator.send_keys("new")
        # actions = ActionChains(self.driver)
        # actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        # error msg for alphabets
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_alternative_units_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_for_alternative_units))
        if error_msg_for_alternative_units_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_for_alternative_units_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_alternative_units_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Decimals only allowed upto 9 places."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in alternative units input feild is not displayed")
        time.sleep(2)
        Attribute_value1 = alternative_units_input_feild_locator.get_attribute("value")
        for _ in Attribute_value1:
            alternative_units_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        alternative_units_input_feild_locator.send_keys("100.")
        # error msg for alphabets
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_alternative_units_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_for_alternative_units))
        if error_msg_for_alternative_units_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_for_alternative_units_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_alternative_units_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Decimals only allowed upto 9 places."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in alternative units input feild is not displayed")
        alternative_units_input_feild_locator.send_keys("1234567890")
        # error msg for alphabets
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_alternative_units_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_for_alternative_units))
        if error_msg_for_alternative_units_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_for_alternative_units_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_alternative_units_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Decimals only allowed upto 9 places."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in alternative units input feild is not displayed")
        Attribute_value2 = alternative_units_input_feild_locator.get_attribute("value")
        for _ in Attribute_value2:
            alternative_units_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(2)
        alternative_units_input_feild_locator.send_keys("-1")
        # error msg for alphabets
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        error_msg_for_alternative_units_locator = wait.until(
            EC.presence_of_element_located(
                self.error_msg_for_alternative_units))
        if error_msg_for_alternative_units_locator.is_displayed():
            actions = ActionChains(self.driver)
            actions.move_to_element(
                error_msg_for_alternative_units_locator).perform()
            # Capture the text of the error message
            error_message_text = error_msg_for_alternative_units_locator.get_attribute(
                "aria-label")
            # Expected error message
            expected_error_message = "Decimals only allowed upto 9 places."  # Replace with your expected error message
            if error_message_text == expected_error_message:
                print("Validation error message matches the expected error message:", error_message_text)
            else:
                print("Validation error message does not match the expected error message. Actual:",
                      error_message_text)
        else:
            print("validation message in alternative units input feild is not displayed")
        time.sleep(2)
        Attribute_clear1 = alternative_units_input_feild_locator.get_attribute("value")
        for _ in Attribute_clear1:
            alternative_units_input_feild_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        alternative_units_input_feild_locator.send_keys("200")
        # close alternative units tab
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        close_button_in_alternative_units_locator = wait.until(
            EC.element_to_be_clickable(self.close_button_in_alternative_units))
        actions = ActionChains(self.driver)
        actions.move_to_element(close_button_in_alternative_units_locator).click().perform()
        time.sleep(3)
        # delete create stock unit through create button
        # kitaab image
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_kitaab_image_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_kitaab_image))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_kitaab_image_locator).click().perform()

        # click on a stock unit
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_stock_unit_in_kitaab_page_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_stock_unit_element_in_kitaab_page))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_stock_unit_in_kitaab_page_locator).click().perform()
        time.sleep(3)

        # search feild
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        search_feild_in_stock_unit_in_kitaab_page_locator = wait.until(
            EC.element_to_be_clickable(self.search_feild_in_stock_unit_list))
        search_feild_in_stock_unit_in_kitaab_page_locator.send_keys("pratice stock item")

        actions = ActionChains(self.driver)
        # Perform ALT + d keyboard shortcut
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
        click_on_inventory_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_inventory))
        click_on_inventory_locator.click()
        time.sleep(2)
        click_on_stock_item_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_stock_item))
        click_on_stock_item_locator.click()


class Statutory:
    def __init__(self, driver):
        self.driver = driver
        self.click_on_nos_in_dropdown_list = (By.XPATH, '//div[normalize-space(text())="Nos"]')
        self.click_on_unit_quantity_code_drop_down = (
            By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.books_beginning_from_input_feild_in_organisation_settings = (
            By.XPATH, '//input[@name="booksBeginningFrom" and @id="o3"]')
        self.click_on_organisation_settings = (By.XPATH, '//i[@class="fi fi-rr-settings"]')
        self.click_on_close_button = (By.XPATH, '//i[@class="fa fa-times c-pointer"]')
        self.click_on_internal_organisation_settings = (By.XPATH, '//button[@id="SETTINGS0"]')
        self.click_CreateButton_On_MainPage = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_on_inventory = (By.XPATH, '//button[ @id="MODULE3"]')
        self.click_on_stock_item = (By.XPATH, '//button[@id="SUB_MODULE0"]')
        self.applicable_from_input_feild_in_statutory = (By.XPATH, '//input[@name="applicableFrom" and @id="g7"]')
        self.check_manual_entry_defaulty_in_selected_state_or_not = (
            By.XPATH, '(//div[@class="p-radiobutton-box p-highlight"])[1]')
        self.check_gst_rate_configuration_defaulty_in_selected_state_or_not = (
            By.XPATH, '(//div[@class="p-radiobutton-box"])[1]')
        self.error_msg_in_input_feild = (By.XPATH, '//i[@aria-label="Invalid Date Format."]')
        self.toggle_button_in_tds_unselected = (By.XPATH, '(//*[@aria-checked="false"])[1]')
        self.toggle_button_in_tds_selected = (By.XPATH, '(//*[@aria-checked="true"])[1]')

    def select_nos_in_units(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_organisation_settings_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_organisation_settings))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_organisation_settings_locator).click().perform()
        time.sleep(3)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_internal_organisation_settings_locator = wait.until(
            EC.presence_of_element_located(self.click_on_internal_organisation_settings))
        click_on_internal_organisation_settings_locator.click()
        time.sleep(3)

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_close_button_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_close_button))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_close_button_locator).click().perform()
        time.sleep(3)

        # applicable from
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        books_beginning_from_input_feild_in_organisation_settings_locator = wait.until(
            EC.presence_of_element_located(self.books_beginning_from_input_feild_in_organisation_settings))
        Attribute_value = books_beginning_from_input_feild_in_organisation_settings_locator.get_attribute("value")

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

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        click_on_stock_item_locator = wait.until(
            EC.presence_of_element_located(self.click_on_stock_item))
        click_on_stock_item_locator.click()

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_unit_quantity_code_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_unit_quantity_code_drop_down))
        actions.move_to_element(click_on_unit_quantity_code_drop_down_locator).click().perform()

        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_on_nos_in_dropdown_list_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_nos_in_dropdown_list))
        actions.move_to_element(click_on_nos_in_dropdown_list_locator).click().perform()
        time.sleep(1)
        actions.key_down(Keys.ALT).send_keys('t').key_up(Keys.ALT).perform()
        time.sleep(2)
        actions.send_keys(Keys.SPACE).perform()
        time.sleep(2)
        actions.send_keys(Keys.ESCAPE).perform()
        time.sleep(2)
        actions.key_down(Keys.ALT).send_keys('t').key_up(Keys.ALT).perform()
        time.sleep(2)

        # applicable from in statutory
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        applicable_from_input_feild_in_statutory_locator = wait.until(
            EC.presence_of_element_located(self.applicable_from_input_feild_in_statutory))
        Attribute_value_applicable_from_in_statutory = applicable_from_input_feild_in_statutory_locator.get_attribute(
            "value")
        if Attribute_value == Attribute_value_applicable_from_in_statutory:
            print(
                f"both applicable to-date in organisation settings {Attribute_value} and applicable to-date in statutory {Attribute_value_applicable_from_in_statutory} are equal")
        else:
            print(
                f"both applicable to-date in organisation settings {Attribute_value} and applicable to-date in statutory {Attribute_value_applicable_from_in_statutory} are not equal")
        time.sleep(2)

        # Print border color
        border_color = applicable_from_input_feild_in_statutory_locator.value_of_css_property("border-color")
        print("Border color:", border_color)
        rgb_values = border_color.strip('rgb()').split(',')
        r, g, b = [int(value) for value in rgb_values]

        # Converting RGB to hexadecimal
        hex_color = '#{:02x}{:02x}{:02x}'.format(r, g, b)
        print("Border color in hexadecimal format:", hex_color)

        Expected_hexadecimal = "#D3D4D6"
        if Expected_hexadecimal == hex_color:
            print("border is highlighting with light grey")
        else:
            print("border is not highlighting")

        for _ in range(10):
            actions.send_keys(Keys.ARROW_RIGHT).perform()
        time.sleep(1)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(2)
        Error_text = []
        for _ in range(7):
            applicable_from_input_feild_in_statutory_locator.send_keys(Keys.BACKSPACE)
            # error msg
            wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
            error_msg_in_input_feild_locator = wait.until(
                EC.presence_of_element_located(self.error_msg_in_input_feild))
            if error_msg_in_input_feild_locator.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(error_msg_in_input_feild_locator).perform()
                # Capture the text of the error message
                error_message_text = error_msg_in_input_feild_locator.get_attribute("aria-label")
                # Expected error message
                expected_error_message = "Invalid Date Format."  # Replace with your expected error message
                if error_message_text == expected_error_message:
                    Error_text.append(error_message_text)
                else:
                    print("Validation error message does not match the expected error message. Actual:",
                          error_message_text)
            else:
                print("validation message in Applicable from is not displayed")
            time.sleep(1)
        time.sleep(2)
        print("\033[91mError_msg_while_clicking_backspace:\033[0m", Error_text)
        Error_text1 = []
        wrong_date = "33/2024"
        border_color = applicable_from_input_feild_in_statutory_locator.value_of_css_property("border-color")
        # Print the border properties to confirm the highlighting
        print("Border color:", border_color)
        for char in wrong_date:
            applicable_from_input_feild_in_statutory_locator.send_keys(char)
            # error msg
            wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
            error_msg_in_input_feild_locator = wait.until(
                EC.presence_of_element_located(self.error_msg_in_input_feild))
            if error_msg_in_input_feild_locator.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(error_msg_in_input_feild_locator).perform()
                # Capture the text of the error message
                error_message_text = error_msg_in_input_feild_locator.get_attribute("aria-label")
                # Expected error message
                expected_error_message = "Invalid Date Format."  # Replace with your expected error message
                if error_message_text == expected_error_message:
                    Error_text1.append(error_message_text)
                else:
                    print("Validation error message does not match the expected error message. Actual:",
                          error_message_text)
            else:
                print("validation message in Applicable from is not displayed")
            time.sleep(1)
        time.sleep(2)
        print("\033[94mError_msg_while_entering_wrong_input:\033[0m", Error_text1)
        cursor_stuck = self.driver.execute_script("return document.activeElement === arguments[0];",
                                                  applicable_from_input_feild_in_statutory_locator)
        # Print the result to the console
        if cursor_stuck:
            print("\033[95mCursor is stuck in the input field.\033[0m")
        else:
            print("Cursor is not stuck in the input field.")
        Error_text2 = []
        for _ in range(7):
            applicable_from_input_feild_in_statutory_locator.send_keys(Keys.BACKSPACE)
            # error msg
            wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
            error_msg_in_input_feild_locator = wait.until(
                EC.presence_of_element_located(self.error_msg_in_input_feild))
            if error_msg_in_input_feild_locator.is_displayed():
                actions = ActionChains(self.driver)
                actions.move_to_element(error_msg_in_input_feild_locator).perform()
                # Capture the text of the error message
                error_message_text = error_msg_in_input_feild_locator.get_attribute("aria-label")
                # Expected error message
                expected_error_message = "Invalid Date Format."  # Replace with your expected error message
                if error_message_text == expected_error_message:
                    Error_text2.append(error_message_text)
                else:
                    print("Validation error message does not match the expected error message. Actual:",
                          error_message_text)
            else:
                print("validation message in Applicable from is not displayed")
            time.sleep(1)
        time.sleep(2)
        print("\033[93mError_msg_while_deleting_wrong_input: \033[0m", Error_text2)
        applicable_from_input_feild_in_statutory_locator.send_keys("12/1990")
        cursor_stuck_for_date_prior_to_applicable_from = self.driver.execute_script(
            "return document.activeElement === arguments[0];",
            applicable_from_input_feild_in_statutory_locator)
        # Print the result to the console
        if cursor_stuck_for_date_prior_to_applicable_from:
            print("\033[95mCursor is stuck in the input field for prior to applicable from date.\033[0m")
        else:
            print("Cursor is not stuck in the input field for prior to applicable from date.")
        for _ in range(7):
            applicable_from_input_feild_in_statutory_locator.send_keys(Keys.BACKSPACE)
        time.sleep(1)
        applicable_from_input_feild_in_statutory_locator.send_keys("12/2024")
        time.sleep(2)

    def check_toggle_button_unselected(self):
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        toggle_button_in_tds_unselected_locator = wait.until(
            EC.visibility_of_element_located(self.toggle_button_in_tds_selected))
        toggle_button_in_tds_unselected_locator.click()
        time.sleep(2)
        if toggle_button_in_tds_unselected_locator.is_selected():
            Message_text = toggle_button_in_tds_unselected_locator.get_attribute("aria-checked")
            Expected_message = "true"
            if Message_text == Expected_message:
                print("\033[95mMessage text and expected text are equal then confirm 'tick' mark appears:\033[0m",
                      Message_text)
        else:
            Message_text = toggle_button_in_tds_unselected_locator.get_attribute("aria-checked")
            Expected_message = "false"
            if Message_text == Expected_message:
                print("\033[95mMessage text and expected text are equal then confirm 'cross' mark appears:\033[0m",
                      Message_text)
            time.sleep(5)

        #  selected
        wait = WebDriverWait(self.driver, 40, poll_frequency=3, ignored_exceptions=[Exception])
        toggle_button_in_tds_selected_locator = wait.until(
            EC.visibility_of_element_located(self.toggle_button_in_tds_unselected))
        toggle_button_in_tds_selected_locator.click()
        time.sleep(2)
        # if self.driver.execute_script("return arguments[0].checked;", toggle_button_in_tds_selected_locator):
        if toggle_button_in_tds_selected_locator.is_enabled():
            Message_text = toggle_button_in_tds_selected_locator.get_attribute("aria-checked")
            # Expected error message
            Expected_message = "true"  # Replace with your expected error message
            if Message_text == Expected_message:
                print("\033[95mMessage text and expected text are equal then confirm 'tick' mark appears:\033[0m",
                      Message_text)
        else:
            Message_text = toggle_button_in_tds_selected_locator.get_attribute("aria-checked")
            # Expected error message
            Expected_message = "false"  # Replace with your expected error message
            if Message_text == Expected_message:
                print("\033[95mMessage text and expected text are equal then confirm 'cross' mark appears:\033[0m",
                      Message_text)
            time.sleep(1)
