from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import NoSuchElementException, TimeoutException, StaleElementReferenceException, \
    ElementNotInteractableException, ElementClickInterceptedException
import time
from selenium.webdriver import Keys
from selenium.webdriver.common.action_chains import ActionChains
from pynput.keyboard import Key, Controller


class ContinousDropDown:
    def __init__(self, driver):
        self.driver = driver
        self.click_organisation_button_drop_down = (
            By.XPATH, '//span[@class="p-dropdown-trigger-icon p-clickable pi pi-chevron-down"]')
        self.select_organisation = (By.XPATH, '//div[normalize-space(text())="Alpha Tech Pvt. Ltd Ravi Kumar G."]')
        self.click_CreateButton_On_MainPage = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_masters_in_create_ledger = (By.XPATH,
                                               '//button[@class="btn btn-light btn-lg font-size-14 text-dark text-start border-radius-5px b-l-highlight"]')
        self.click_on_ledgers_locator = (By.XPATH, '//button[@id="SUB_MODULE2"]')
        self.under_group_input_feild = (By.XPATH, '//input[@name="underGroup" and @id="i2"]')
        self.select_sundry_debtors_group_in_undergroup_dropdown = (
            By.XPATH, '//div[normalize-space(text())="Sundry Creditors"]')
        self.click_registration_type_drop_down = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[2]')
        self.registration_type_list = (
            By.XPATH, '//div[normalize-space(text())="Regular"]//ancestor::ul//child::div')
        self.check_default_value_in_registration_type = (
            By.XPATH, '//input[@name="regestrationType" and @placeholder="Registration Type"]')
        self.click_price_list_drop_down = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.click_on_price_level_1 = (By.XPATH, '//div[normalize-space(text())="Price Level-1"]')
        self.price_level_input_feild = (By.XPATH, '//input[@ id="prl" and @name="priceLevelId"] ')
        self.list_in_price_list = (By.XPATH, '//div[normalize-space(text())="Not Applicable"]//ancestor::ul//li//div')
        self.country_drop_down_click = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[3]')
        self.country_list_get = (By.XPATH, '//div[normalize-space(text())="Not Available"]//ancestor::ul//child::div')
        self.move_to_country_text = (By.XPATH,'(//*[@class="font-size-14 l-mb"])[7]')
        self.not_applicable_in_element = (By.XPATH, '//div[normalize-space(text())="Not Applicable"]')
        self.description_input_feild_element = (By.XPATH, '//textarea[@name="description"  and @id="de"]')
        self.description_check_box_click_element = (
            By.XPATH,
            '//label[normalize-space(text())="Provide Description"]//parent::div//child::div[@class="p-checkbox p-component"]')
        self.whether_transporter_check_box = (
            By.XPATH, '(//label[normalize-space(text())="Whether Transporter"]//parent::div//child::div)[3]')
        self.country_drop_down_input_feild = (By.XPATH, '//input[@id="b2" and @name="country"]')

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

    def check_registration_type(self):
        # actions = ActionChains(self.driver)
        # # Perform ALT + P keyboard shortcut
        # actions.key_down(Keys.ALT).send_keys('p').key_up(Keys.ALT).perform()
        # time.sleep(1)
        # actions = ActionChains(self.driver)
        # # Perform CTRL + Right Arrow keyboard shortcut
        # actions.key_down(Keys.CONTROL).send_keys(Keys.ARROW_RIGHT).key_up(Keys.CONTROL).perform()
        #
        # wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        # click_price_list_drop_down_locator = wait.until(
        #     EC.presence_of_element_located(self.click_price_list_drop_down))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(
        #     click_price_list_drop_down_locator).click().perform()
        #
        # wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        # list_in_price_list_locator = wait.until(
        #     EC.presence_of_all_elements_located(self.list_in_price_list))
        # print(len(list_in_price_list_locator))
        #
        # Element_list = [element.text for element in list_in_price_list_locator]
        # length_of_element_list = len(Element_list)
        # print(Element_list)
        #
        # for i in range(length_of_element_list):
        #     # Re-locate all elements in each iteration to avoid stale element reference
        #     list_in_price_list_locator = wait.until(
        #         EC.presence_of_all_elements_located(self.list_in_price_list))
        #     element1 = list_in_price_list_locator[i]
        #     actions = ActionChains(self.driver)
        #     actions.move_to_element(element1).perform()
        #     time.sleep(0.5)
        #     actions = ActionChains(self.driver)
        #     actions.move_to_element(element1).click().perform()
        #     toop_tip_text = list_in_price_list_locator.get_attribute("title")
        #     print(toop_tip_text)
        #     # self.driver.execute_script("arguments[0].click();", element1)
        #     time.sleep(1)
        #     wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        #     click_price_list_drop_down_locator = wait.until(
        #         EC.presence_of_element_located(self.click_price_list_drop_down))
        #     actions.move_to_element(click_price_list_drop_down_locator).click().perform()
        #     time.sleep(0.5)
        # actions = ActionChains(self.driver)
        # actions.send_keys(Keys.ESCAPE).perform()
        # time.sleep(1)
        # # price level input feild
        # wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        # price_level_input_feild_locator = wait.until(
        #     EC.presence_of_element_located(self.price_level_input_feild))
        # attribute_value = price_level_input_feild_locator.get_attribute("value")
        # for _ in attribute_value:
        #     price_level_input_feild_locator.send_keys(Keys.BACKSPACE)
        # time.sleep(1)
        # input_text = "Price Level-1"
        # for char in input_text:
        #     price_level_input_feild_locator.send_keys(char)
        #     time.sleep(0.5)
        # time.sleep(1)
        # actions = ActionChains(self.driver)
        # actions.send_keys(Keys.ARROW_DOWN).perform()
        # time.sleep(0.5)
        # actions = ActionChains(self.driver)
        # actions.send_keys(Keys.ENTER).perform()
        # wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        # click_on_price_level_1_locator = wait.until(
        #     EC.presence_of_element_located(self.click_on_price_level_1))
        # actions.move_to_element(click_on_price_level_1_locator).click().perform()

        # country dropdown
        actions = ActionChains(self.driver)
        # Perform ALT + P keyboard shortcut
        actions.key_down(Keys.ALT).send_keys('b').key_up(Keys.ALT).perform()
        time.sleep(2)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        country_drop_down_click_locator = wait.until(
            EC.presence_of_element_located(self.country_drop_down_click))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            country_drop_down_click_locator).click().perform()

        wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        country_list_get_lists = wait.until(
            EC.presence_of_all_elements_located(self.country_list_get))
        print(len(country_list_get_lists))

        Element_list = [element.text for element in country_list_get_lists]
        length_of_element_list = len(Element_list)
        print("Element_list:",Element_list)

        # wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
        # move_to_country_text_locator = wait.until(
        #     EC.presence_of_element_located(self.move_to_country_text))
        # self.driver.execute_script("arguments[0].scrollIntoView(true);", move_to_country_text_locator)
        # time.sleep(1)
        for i in range(length_of_element_list):
            # Re-locate all elements in each iteration to avoid stale element reference
            country_list_get_lists = wait.until(
                EC.presence_of_all_elements_located(self.country_list_get))
            element1 = country_list_get_lists[i]
            actions = ActionChains(self.driver)
            # location = element1.location
            # print(location)
            # size = element1.size
            # print(size)
            # x_offset = size['width'] / 2
            # print(x_offset)
            # y_offset = size['height'] / 2
            # print(y_offset)
            # actions.move_to_element_with_offset(element1,x_offset,y_offset).perform()
            # time.sleep(1)
            actions.move_to_element(element1).perform()
            toop_tip_text = element1.get_attribute("title")
            print(f"the tool tip displayed is:", toop_tip_text)
            time.sleep(0.5)
            actions.move_to_element(element1).click().perform()
            time.sleep(0.5)
            # self.driver.execute_script("arguments[0].click();", element1)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3, ignored_exceptions=[Exception])
            country_drop_down_click_locator = wait.until(
                EC.presence_of_element_located(self.country_drop_down_click))
            actions.move_to_element(country_drop_down_click_locator).click().perform()

    def description_text_area_extension(self):
        actions = ActionChains(self.driver)
        # Perform ALT + P keyboard shortcut
        actions.key_down(Keys.ALT).send_keys('p').key_up(Keys.ALT).perform()
        # description check box
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        description_check_box_click_element_locator = wait.until(
            EC.element_to_be_clickable(self.description_check_box_click_element))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(description_check_box_click_element_locator).click().perform()
        self.driver.execute_script("arguments[0].click();", description_check_box_click_element_locator)
        time.sleep(1)
        actions.send_keys(Keys.ESCAPE).perform()
        # resize the text area
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        description_input_feild_element_locator_text_area = wait.until(
            EC.presence_of_element_located(self.description_input_feild_element))
        text = "Dinesh123@" * 15
        description_input_feild_element_locator_text_area.send_keys(text)
        value = description_input_feild_element_locator_text_area.get_attribute("rows")
        print("Current rows value:", value)

        # Change the rows attribute value to 5 using JavaScript
        self.driver.execute_script("arguments[0].setAttribute('rows', '10');",
                                   description_input_feild_element_locator_text_area)
        time.sleep(3)
        self.driver.execute_script("arguments[0].setAttribute('rows','2');",
                                   description_input_feild_element_locator_text_area)
        time.sleep(3)
        self.driver.execute_script("arguments[0].setAttribute('rows','7');",
                                   description_input_feild_element_locator_text_area)
        time.sleep(3)
        self.driver.execute_script("arguments[0].setAttribute('rows','3');",
                                   description_input_feild_element_locator_text_area)
        time.sleep(3)
        # location = description_input_feild_element_locator_text_area.location
        # print(location)
        # size = description_input_feild_element_locator_text_area.size
        # print(size)
        # resize_handle_x = location['x'] + size['width']
        # resize_handle_y = location['y'] + size['height']
        # print(resize_handle_x)
        # print(resize_handle_y)
        #
        # # Move to the resize handle and perform the drag action
        # # Move slightly inside the corner to ensure we are grabbing the resize handle
        # actions.move_to_element_with_offset(description_input_feild_element_locator_text_area, size['width'],
        #                                     size['height'])
        # actions.click_and_hold()
        # actions.move_by_offset(100, 50)  # Adjust the offsets to resize the textarea
        # actions.release()
        # actions.perform()

        wait = WebDriverWait(self.driver, timeout=30, poll_frequency=3, ignored_exceptions=[TimeoutException])
        whether_transporter_check_box_locator = wait.until(
            EC.presence_of_element_located(self.whether_transporter_check_box))
        self.driver.execute_script("arguments[0].click();", whether_transporter_check_box_locator)
