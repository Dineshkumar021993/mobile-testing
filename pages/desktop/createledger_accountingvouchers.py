import allure
from selenium.common import NoSuchElementException, TimeoutException, StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_locator = (By.ID, "emailOrPhoneNum")
        self.nextbutton_locator = (By.XPATH, "//button[@data-testid= 'sign-in-verify']")
        self.password_locator = (By.XPATH, "//input[@data-testid='password-input']")
        self.login_button_locator = (By.XPATH, "//button[@type='submit']")

    def enter_username(self, username):
        self.driver.find_element(*self.username_locator).send_keys(username)

    def click_NextButton(self):
        self.driver.find_element(*self.nextbutton_locator).click()
        time.sleep(3)

    def enter_password(self, password):
        self.driver.find_element(*self.password_locator).send_keys(password)

    def click_login_button(self):
        self.driver.find_element(*self.login_button_locator).click()


@allure.severity(allure.severity_level.CRITICAL)
class CreateLedgerAccountingVouchers:
    def __init__(self, driver):
        self.driver = driver

        self.click_CreateButton_On_MainPage = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_on_Accounting_vouchers_on_createledger = (By.XPATH,
                                                             '//button[@class="btn btn-link btn-lg font-size-14 text-dark text-start border-radius-5px" and  @id="MODULE1"]')
        self.click_on_Accounting_vouchers_sales_on_createledger = (By.ID, "SUB_MODULE0")
        self.click_on_customerDetails_dropdown_on_createledger = (By.ID, "i2")
        self.scrollDown_on_customerDetails_dropdown_on_createledger = (By.ID, "i2-option-11")
        self.scrollUp_on_customerDetails_dropdown_on_createledger = (By.XPATH, '//li[text()="Sales Order"]')
        self.check_element_on_customerDetails_dropdown_on_createledger = (By.ID, 'i2-option-7')
        self.click_on_3buttons_on_customerDetails = (
            By.XPATH, '(//button[@class="btn btn-link text-primary btn-sm"])[1]')
        self.click_on_3buttons_BillAllocations_on_customerDetails = (
            By.XPATH, '//button[@class="btn btn-link text-dark shadow-none text-dec-none"]')
        self.click_on_3buttons_BillAllocations_selectButton_on_customerDetails = (By.XPATH,
                                                                                  '(//input[@class="MuiInputBase-input MuiOutlinedInput-input MuiInputBase-inputSizeSmall MuiInputBase-inputAdornedEnd MuiAutocomplete-input MuiAutocomplete-inputFocused css-b52kj1"])[4]')
        self.click_on_3buttons_BillAllocations_selectButton_yes_on_customerDetails = (
            By.XPATH, '//li[@class="MuiAutocomplete-option Mui-focused" and text()="Yes"]')
        self.click_on_3buttons_BillAllocations_select_cr_dr_dropdown_customerDetails = (By.XPATH,
                                                                                        '(//input[@class="MuiInputBase-input MuiOutlinedInput-input MuiInputBase-inputSizeSmall MuiInputBase-inputAdornedEnd MuiAutocomplete-input MuiAutocomplete-inputFocused css-b52kj1"])[5]')

    def Click_CreateButton_On_MainPage(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_CreateButton_On_MainPage = wait.until(
            EC.presence_of_element_located(self.click_CreateButton_On_MainPage))
        Click_CreateButton_On_MainPage.click()

    def Click_on_Accounting_vouchers_on_createledger(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_on_Accounting_vouchers_on_createledger = wait.until(
            EC.presence_of_element_located(self.click_on_Accounting_vouchers_on_createledger))
        Click_on_Accounting_vouchers_on_createledger.click()

    def Click_on_Accounting_vouchers_sales_on_createledger(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_on_Accounting_vouchers_sales_on_createledger = wait.until(
            EC.presence_of_element_located(self.click_on_Accounting_vouchers_sales_on_createledger))
        Click_on_Accounting_vouchers_sales_on_createledger.click()

    def Click_on_customerDetails_dropdown_on_createledger(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_on_customerDetails_dropdown_on_createledger = wait.until(
            EC.presence_of_element_located(self.click_on_customerDetails_dropdown_on_createledger))
        Click_on_customerDetails_dropdown_on_createledger.click()

    def Scrolldown_on_customerDetails_dropdown_on_createledger(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Scrolldown_on_customerDetails_dropdown_on_createledger = wait.until(
            EC.presence_of_element_located(self.scrollDown_on_customerDetails_dropdown_on_createledger))
        self.driver.execute_script("arguments[0].scrollIntoView();",
                                   Scrolldown_on_customerDetails_dropdown_on_createledger)

    def ScrollUp_on_customerDetails_dropdown_on_createledger(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        ScrollUp_on_customerDetails_dropdown_on_createledger = wait.until(
            EC.presence_of_element_located(self.scrollUp_on_customerDetails_dropdown_on_createledger))
        self.driver.execute_script("arguments[0].scrollIntoView();",
                                   ScrollUp_on_customerDetails_dropdown_on_createledger)

    def Check_element_on_customerDetails_dropdown_on_createledger(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Check_element_on_customerDetails_dropdown_on_createledger = wait.until(
            EC.presence_of_element_located(self.check_element_on_customerDetails_dropdown_on_createledger))
        Check_element_on_customerDetails_dropdown_on_createledger.click()

    def Click_on_3buttons_on_customerDetails(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_on_3buttons_on_customerDetails = wait.until(
            EC.presence_of_element_located(self.click_on_3buttons_on_customerDetails))
        Click_on_3buttons_on_customerDetails.click()

    def Click_on_3buttons_BillAllocations_on_customerDetails(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_on_3buttons_BillAllocations_on_customerDetails = wait.until(
            EC.presence_of_element_located(self.click_on_3buttons_BillAllocations_on_customerDetails))
        Click_on_3buttons_BillAllocations_on_customerDetails.click()

    def Click_on_3buttons_BillAllocations_selectButton_on_customerDetails(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_on_3buttons_BillAllocations_selectButton_on_customerDetails = wait.until(
            EC.presence_of_element_located(self.click_on_3buttons_BillAllocations_selectButton_on_customerDetails))
        switchingToPopUpWindowToADDAddress = self.driver.window_handles[-1]
        self.driver.switch_to.window(switchingToPopUpWindowToADDAddress)
        Click_on_3buttons_BillAllocations_selectButton_on_customerDetails.click()

    def Click_on_3buttons_BillAllocations_selectButton_yes_on_customerDetails(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_on_3buttons_BillAllocations_selectButton_yes_on_customerDetails = wait.until(
            EC.presence_of_element_located(self.click_on_3buttons_BillAllocations_selectButton_yes_on_customerDetails))
        Click_on_3buttons_BillAllocations_selectButton_yes_on_customerDetails.click()
