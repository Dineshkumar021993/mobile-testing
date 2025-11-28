from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import NoSuchElementException, TimeoutException, StaleElementReferenceException, \
    ElementNotInteractableException, ElementClickInterceptedException
import time
from selenium.webdriver import Keys
from selenium.webdriver.common.action_chains import ActionChains
from pynput.keyboard import Key, Controller


class LoginPageDataDrivenTesting:
    def __init__(self, driver):
        self.driver = driver
        self.username_locator = (By.ID, "emailOrPhoneNum")
        self.nextbutton_locator = (By.XPATH, '//button[@data-testid="sign-in-verify"]')
        self.password_locator = (By.XPATH, '//input[@id="password"]')
        self.login_button_locator = (By.XPATH, '//button[normalize-space(text())="Sign in"]')
        self.click_on_image = (By.XPATH, '//*[@class="avatar-rounded-img"]')
        self.click_on_logout = (By.XPATH, '//button[@class="btn btn-link text-danger"]')
        self.click_CreateButton_On_MainPage = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_masters_in_create_ledger = (By.XPATH,
                                               '//button[@class="btn btn-light btn-lg font-size-14 text-dark text-start border-radius-5px b-l-highlight"]')
        self.click_on_ledgers_locator = (By.XPATH, '//button[@id="SUB_MODULE2"]')
        self.ledger_name_feild = (By.XPATH, '//input[@id="i1" and @placeholder="Ledger Name"]')
        self.under_group_input_feild = (By.XPATH, '//input[@name="underGroup" and @id="i2"]')
        self.select_sundry_debtors_group_in_undergroup_dropdown = (
            By.XPATH, '//div[normalize-space(text())="Sundry Creditors"]')
        self.click_registration_type_drop_down = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[2]')
        self.registration_type_list = (By.XPATH, '//div[normalize-space(text())="Regular"]/ancestor::ul//li')

    def enter_username(self, username):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        enter_username = wait.until(
            EC.presence_of_element_located(self.username_locator))
        enter_username.send_keys(username)
        time.sleep(1)

    def click_NextButton(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        Click_next_button = wait.until(
            EC.element_to_be_clickable(self.nextbutton_locator))
        self.driver.execute_script("arguments[0].click();", Click_next_button)
        time.sleep(1)

    def enter_password(self, password):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException,
                                                 TimeoutException])
        enter_password = wait.until(
            EC.presence_of_element_located(self.password_locator))
        enter_password.send_keys(password)
        time.sleep(1)

    def click_login_button(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_login_button = wait.until(
            EC.element_to_be_clickable(self.login_button_locator))
        self.driver.execute_script("arguments[0].click();", Click_login_button)
        time.sleep(1)

    def log_out_click(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        click_on_image_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_image))
        self.driver.execute_script("arguments[0].click();", click_on_image_locator)
        time.sleep(1)

    def click_logout(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        click_on_logout_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_logout))
        self.driver.execute_script("arguments[0].click();", click_on_logout_locator)
        time.sleep(1)

    def ledger_name(self):
        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_CreateButton_On_MainPage_locator = wait.until(
            EC.element_to_be_clickable(self.click_CreateButton_On_MainPage))
        self.driver.execute_script("arguments[0].click();", Click_CreateButton_On_MainPage_locator)

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_masters_in_create_ledger_locator = wait.until(
            EC.presence_of_element_located(self.click_masters_in_create_ledger))
        Click_masters_in_create_ledger_locator.click()

        wait = WebDriverWait(self.driver, timeout=50, poll_frequency=3,
                             ignored_exceptions=[Exception, TimeoutException])
        Click_on_ledgers = wait.until(
            EC.presence_of_element_located(self.click_on_ledgers_locator))
        Click_on_ledgers.click()

    def ledger_name_input_feild(self):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        ledger_name_placeholder = wait.until(
            EC.presence_of_element_located(self.ledger_name_feild))
        return ledger_name_placeholder

    def ledger_name_input_feild1(self, ledgername):
        ledger_name_placeholder1 = self.ledger_name_input_feild()
        ledger_name_placeholder1.send_keys(ledgername)
        Attribute_value = ledger_name_placeholder1.get_attribute("value")
        for _ in Attribute_value:
            ledger_name_placeholder1.send_keys(Keys.BACKSPACE)
            time.sleep(0.3)
        time.sleep(1)

    def ledger_name_input_feild_for_100_characters(self, ledgernamewith100):
        ledger_name_placeholder2 = self.ledger_name_input_feild()
        ledger_name_placeholder2.send_keys(ledgernamewith100)
        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()

    def select_sundry_creditors(self):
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

    def registration_type(self, frd_list):
        wait = WebDriverWait(self.driver, timeout=40, poll_frequency=3, ignored_exceptions=[TimeoutException])
        click_registration_type_drop_down_locator = wait.until(
            EC.element_to_be_clickable(self.click_registration_type_drop_down))
        actions = ActionChains(self.driver)
        actions.move_to_element(
            click_registration_type_drop_down_locator).click().perform()

        click_registration_type_dropdown_list_locator = wait.until(
            EC.presence_of_all_elements_located(self.registration_type_list))
        Elements_list_registration_type_matched_elements = []
        Elements_list_registration_type_unmatched_elements = []
        for element in click_registration_type_dropdown_list_locator:
            element_text = element.text
            if any(item in element_text for item in frd_list):
                Elements_list_registration_type_matched_elements.append(element_text)
            else:
                Elements_list_registration_type_unmatched_elements.append(element_text)

        print("Elements_list_matched:", Elements_list_registration_type_matched_elements)
        print("Elements_list_unmatched:", Elements_list_registration_type_unmatched_elements)


