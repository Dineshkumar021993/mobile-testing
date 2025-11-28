import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

from selenium.webdriver.support.ui import Select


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
class createButtonOnMainPage:
    def __init__(self, driver):
        self.driver = driver

        self.clickCreateButtonOnMainPage = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_on_masters_on_clickbutton_mainpage = (By.ID, "MODULE0")
        self.click_on_submoduleledgersinMasters_on_clickbutton_mainpage = (By.ID, "SUB_MODULE0")
        self.click_on_ledgername_in_ledgers_clickbuttonmainpage = (By.XPATH, '//input[@name="name" and @id = "i1"]')
        self.click_on_undergroup_in_ledger_in_createpage = (By.XPATH,
                                                            '//input[@class="MuiInputBase-input MuiOutlinedInput-input MuiInputBase-inputSizeSmall MuiInputBase-inputAdornedEnd MuiAutocomplete-input MuiAutocomplete-inputFocused css-1sjfbv0" and @id = "i2"]')
        self.click_on_undergroup_in_ledger_in_createpage1 = (By.XPATH, '//li[text()="Secured Loans"]')
        self.click_on_preferences_in_createLedger = (By.ID, "M1")

        self.click_on_preferences_insideOption_selectCurrency_in_createLedger = (
            By.XPATH, '//input[@name = "orgCurrencyId"]')
        self.click_on_preferences_insideOption_selectCurrency_in_createLedger1 = (
            By.XPATH, '//li[text()="Indian Rupees"]')
        self.click_on_preferences_insideOption_selectMaintainBillByBill_in_createLedger = (By.XPATH,
                                                                                           '//input[@id="P14"]//parent::div[@class="p-hidden-accessible"]//following-sibling::div[@class="p-checkbox-box"]')
        self.click_on_preferences_insideOption_selectcreditperiod_in_createLedger = (By.ID, "P15")
        self.click_on_invertoryvaluesaffected_in_preferences_in_createledger = (
            By.ID, 'P13')
        self.click_on_costcentersapplicable_in_preferences_in_createledger = (
            By.XPATH, '//input[@id = "P19"]')
        self.click_on_treat_as_dutiesandtaxes_dropdown_in_preferences_in_createledger = (By.ID,
                                                                                         'P23')
        self.click_on_treat_as_dutiesandtaxes_dropdown_selectApplicable_in_preferences_in_createledger = (
            By.XPATH, '//li[text()="Not Applicable"]')
        self.click_on_IntrestCalculation_in_preferences_in_createledger = (
            By.XPATH, '//div[@class="p-inputswitch p-component"]')
        self.click_on_Intrestparameters_in_preferences_in_createledger = (By.XPATH, '//li[text()="Yes"]')
        self.click_on_Intrestparameters_overrideparamerers_in_preferences_in_createledger = (By.XPATH,
                                                                                             '(//div[@class="MuiAutocomplete-endAdornment css-ijjusp"]//child::button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-vxowjc"])[5]')
        self.click_on_Intrestparameters_overrideparamerers_click_in_preferences_in_createledger = (
            By.XPATH, '//li[@id = "aic2-option-0" and @class="MuiAutocomplete-option Mui-focused"]')
        self.click_on_Intrestparameters_overrideAdvancedparamerers_click_in_preferences_in_createledger = (By.XPATH,
                                                                                                           '(//div[@class="MuiAutocomplete-endAdornment css-ijjusp"]//child::button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-vxowjc"])[6]')
        self.click_on_Intrestparameters_overrideAdvancedparamerers_click_No_in_preferences_in_createledger = (
            By.XPATH, '//li[@id="aic3-option-1"]')

    def ClickCreateButtonOnmainPage(self):
        self.driver.find_element(*self.clickCreateButtonOnMainPage).click()

    def Click_on_masters_on_clickbutton_mainpage(self):
        self.driver.find_element(*self.click_on_masters_on_clickbutton_mainpage).click()

    def Click_on_submoduleledgersinMasters_on_clickbutton_mainpage(self):
        self.driver.find_element(*self.click_on_submoduleledgersinMasters_on_clickbutton_mainpage).click()

    def Click_on_ledgername_in_ledgers_clickbuttonmainpage(self, ledgername):
        self.driver.find_element(*self.click_on_ledgername_in_ledgers_clickbuttonmainpage).send_keys(ledgername)

    def Click_on_undergroup_in_ledger_in_createpage(self):
        self.driver.find_element(*self.click_on_undergroup_in_ledger_in_createpage).click()

        # select = Select(dropdown)
        # select.select_by_visible_text("Vehicles")

    def Click_on_undergroup_in_ledger_in_createpage1(self):
        self.driver.find_element(*self.click_on_undergroup_in_ledger_in_createpage1).click()

    def Click_on_preferences_in_createLedger(self):
        self.driver.find_element(*self.click_on_preferences_in_createLedger).click()

    def Click_on_preferences_insideOption_selectCurrency_in_createLedger(self):
        # self.driver.find_element(*self.click_on_preferences_insideOption_selectCurrency_in_createLedger).click()
        switchingToPopUpWindowTocloseAddressBar = self.driver.window_handles[-1]
        self.driver.switch_to.window(switchingToPopUpWindowTocloseAddressBar)
        self.driver.find_element(*self.click_on_preferences_insideOption_selectCurrency_in_createLedger).click()

    def Click_on_preferences_insideOption_selectCurrency_in_createLedger1(self):
        self.driver.find_element(*self.click_on_preferences_insideOption_selectCurrency_in_createLedger1).click()
        # self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def Click_on_preferences_insideOption_selectMaintainBillByBill_in_createLedger(self):
        self.driver.find_element(
            *self.click_on_preferences_insideOption_selectMaintainBillByBill_in_createLedger).click()

    def Click_on_preferences_insideOption_selectcreditperiod_in_createLedger(self, creditperiod):
        self.driver.find_element(*self.click_on_preferences_insideOption_selectcreditperiod_in_createLedger).send_keys(
            creditperiod)

    def Click_on_invertoryvaluesaffected_in_preferences_in_createledger(self):
        self.driver.find_element(*self.click_on_invertoryvaluesaffected_in_preferences_in_createledger).click()

    def Click_on_costcentersapplicable_in_preferences_in_createledger(self):
        self.driver.find_element(*self.click_on_costcentersapplicable_in_preferences_in_createledger).click()
        # self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def Click_on_treat_as_dutiesandtaxes_dropdown_in_preferences_in_createledger(self):
        self.driver.find_element(*self.click_on_treat_as_dutiesandtaxes_dropdown_in_preferences_in_createledger).click()

    def Click_on_treat_as_dutiesandtaxes_dropdown_selectApplicable_in_preferences_in_createledger(self):
        self.driver.find_element(
            *self.click_on_treat_as_dutiesandtaxes_dropdown_selectApplicable_in_preferences_in_createledger).click()

    def Click_on_IntrestCalculation_in_preferences_in_createledger(self):
        self.driver.find_element(*self.click_on_IntrestCalculation_in_preferences_in_createledger).click()

    def Click_on_Intrestparameters_in_preferences_in_createledger(self):
        self.driver.find_element(*self.click_on_Intrestparameters_in_preferences_in_createledger).click()

    def Click_on_Intrestparameters_overrideparamerers_in_preferences_in_createledger(self):
        self.driver.find_element(
            *self.click_on_Intrestparameters_overrideparamerers_in_preferences_in_createledger).click()

    def Click_on_Intrestparameters_overrideparamerers_click_in_preferences_in_createledger(self):
        self.driver.find_element(
            *self.click_on_Intrestparameters_overrideparamerers_click_in_preferences_in_createledger).click()

    def Click_on_Intrestparameters_overrideAdvancedparamerers_click_in_preferences_in_createledger(self):
        self.driver.find_element(
            *self.click_on_Intrestparameters_overrideAdvancedparamerers_click_in_preferences_in_createledger).click()

    def Click_on_Intrestparameters_overrideAdvancedparamerers_click_No_in_preferences_in_createledger(self):
        self.driver.find_element(
            *self.click_on_Intrestparameters_overrideAdvancedparamerers_click_No_in_preferences_in_createledger).click()
