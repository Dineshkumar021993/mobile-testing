from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import NoSuchElementException, TimeoutException, StaleElementReferenceException, \
    ElementNotInteractableException, ElementClickInterceptedException
import time
from selenium.webdriver import Keys
from selenium.webdriver.common.action_chains import ActionChains
from pynput.keyboard import Key, Controller
import pyautogui


class RemainingPage:
    def __init__(self, driver):
        self.driver = driver
        self.click_on_accounting_vouchers_element = (By.XPATH, '//*[@id="MODULE1"]')
        self.click_on_sales = (By.XPATH, '//button[@id="SUB_MODULE0"]')
        self.click_on_configurations = (By.XPATH, '//span[normalize-space(text())="Configurations"]')
        # self.check_boxes = (By.XPATH, '//*[@class="p-checkbox-box p-highlight"]')
        self.check_boxes = (By.XPATH, '//*[@class="p-checkbox p-component p-checkbox-checked"]')
        self.single_check_box = (By.XPATH, '(//*[@class="p-checkbox p-component p-checkbox-checked"])[1]')
        self.label_single_text = (By.XPATH, '//label[normalize-space(text())="Provide Price List"]')
        self.voucher_no_series_input_feild = (By.XPATH, '//input[@id="Gp-voucherNumSeries"]')

    def click_on_accounting_vouchers(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        click_on_accounting_vouchers_element_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_accounting_vouchers_element))
        # self.driver.execute_script("arguments[0].click();", click_on_accounting_vouchers_element_locator)
        click_on_accounting_vouchers_element_locator.click()
        time.sleep(3)
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        click_on_sales_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_sales))
        click_on_sales_locator.click()
        time.sleep(3)
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        click_on_configurations_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_configurations))
        click_on_configurations_locator.click()
        time.sleep(3)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.ESCAPE).perform()

    def check_boxes_checking(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        check_boxes_locators = wait.until(
            EC.presence_of_all_elements_located(self.check_boxes))
        for element in check_boxes_locators:
            if element.is_enabled():
                print("Checkbox is selected by default.")
            else:
                print("Checkbox is not selected by default.")
            actions = ActionChains(self.driver)
            actions.move_to_element(element).click().perform()
            time.sleep(2)
            print("check box un-clicked")
            time.sleep(6)

    def find_gap(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        single_check_box_locator = wait.until(
            EC.presence_of_element_located(self.single_check_box))
        location_check_box = single_check_box_locator.location
        print(location_check_box)
        size_check_box = single_check_box_locator.size
        print(size_check_box)

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        label_single_text_locator = wait.until(
            EC.presence_of_element_located(self.label_single_text))
        text_location = label_single_text_locator.location
        print(text_location)
        size_text = label_single_text_locator.size
        print(size_text)

    def voucher_no_series(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        voucher_no_series_input_feild_locator = wait.until(
            EC.presence_of_element_located(self.voucher_no_series_input_feild))
        Attribute_value = voucher_no_series_input_feild_locator.get_attribute("value")
        print(Attribute_value)
