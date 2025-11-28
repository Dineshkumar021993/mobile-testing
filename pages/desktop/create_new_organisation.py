import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time
from selenium.webdriver.common.keys import Keys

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
class CreateNewOrganisation:
    def __init__(self, driver):
        self.driver = driver

        self.click_on_new_organisation = (By.XPATH, "//*[contains(text(), 'New Organization')]")
        self.enter_legal_name_in_primary_details = (By.XPATH, '//input[@id="PR_1" or @name="legalName"]')
        self.enter_display_name_in_primary_details_in_new_organisation = (
            By.XPATH, '//input[@id="PR_2" or @name ="displayName"]')
        self.country_drop_down_in_primary_details_in_new_organisation = (By.XPATH,
                                                                         '(//button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[1]')
        self.check_drop_down_scrolldown_in_country_drop_down = (
            By.XPATH, '//*[text()="Zimbabwe" or @id ="PR_3-option-194"]')
        self.check_drop_down_scrollup_in_country_drop_down = (
            By.XPATH, '//*[text()="Afghanistan" or @id ="PR_3-option-0"]')
        self.select_element_in_country_drop_down_in_primary_details_in_new_organisation = (
            By.XPATH, '//*[text()="Hungary" or @id="PR_3-option-74"]')
        self.enter_gstin_no_in_primary_details = (By.XPATH, '//input[@name= "gstin" and @id="PR_4"]')
        self.click_incorporate_dropdown_in_primary_details = (By.XPATH,
                                                              '(//button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[2]')
        self.check_incorporate_scrolldown_by_others_in_primary_details = (
            By.XPATH, '//*[text()="others" or @id="PR_5-option-15"]')
        self.check_incorporate_scrollUp_by_foreignCompany_in_primary_details = (
            By.XPATH, '//*[text()="Foreign Company" or @id ="PR_5-option-0"]')
        self.check_incorporate_element_in_primary_details = (
            By.XPATH, '//*[text()="Private Limited Company" or @id="PR_5-option-8"]')
        self.enter_email_address_in_primary_details_in_create_organisation = (
            By.XPATH, '//input[@name="email" or @id ="PR_6"]')
        self.click_on_AddAddress_in_primary_details_in_create_organisation = (
            By.XPATH, '//button[@id="ADDADRS" and @class="btn btn-link text-dark"]')
        self.click_AddNew_in_AddAddress_in_primary_details_in_new_org = (
            By.XPATH,
            '//button[@id = "ADDRESS_NEW" or @class="btn btn-link border-0 text-color-2 mailing-btn p-l-r-20"]')
        self.enter_title_in_AddAddress_in_primary_details_in_new_org = (By.XPATH, '//*[@id="ADD_1" or @name ="title"]')
        self.enter_city_in_AddAddress_in_primary_details_in_new_org = (By.XPATH, '//*[@id="ADD_2" or @name ="city"]')
        self.select_state_in_AddAddress_in_primary_details_in_new_org = (By.XPATH,
                                                                         '(//button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[3]')
        self.check_statebutton_scrolldown_dropdown_in_AddAddress_in_primary_details_in_new_org = (
            By.XPATH, '//*[text()="West Bengal" or @id="ADD_3-option-35"]')
        self.check_statebutton_scrollup_dropdown_in_AddAddress_in_primary_details_in_new_org = (
            By.XPATH, '//*[text()="Andaman and Nicobar Islands" or @id="ADD_3-option-0"]')
        self.check_element_in_statebutton_in_AddAddress_in_primary_details_in_new_org = (
            By.XPATH, '//*[text()="Karnataka" or @id="ADD_3-option-15"]')
        self.enter_address_in_addaddress_in_primary_details_in_new_org = (
            By.XPATH, '//div[@class="p-rel"]//child::textarea[@name="address" or @id="ADD_4"]')
        self.enter_pincode_in_AddAddress_in_primary_details_in_new_org = (
            By.XPATH, '//input[@name="pincode" or @id="ADD_5"]')
        self.enter_phoneno_in_AddAddress_in_primary_details_in_new_org = (
            By.XPATH, '//input[@name ="phoneNumber" or id="ADD_6"]')
        self.click_closebutton_in_AddAddress_in_primary_details_in_new_org = (By.XPATH,
                                                                              '(//button[text()="Close" and @class="btn btn-outline-secondary p-l-24 p-r-24 body-text-color shadow-none"])[2]')
        self.click_closebutton_in_address_in_AddAddress_in_primary_details_in_new_org = (
            By.XPATH, '//button[text()="Close" and @id="ADDRESS_CLS"]')
        self.click_on_Additional_details_preferences_in_create_organisation = (By.XPATH,'//li[@class="list-group-item"]//child::span[text()="ALT + 1"]')
        self.click_on_Apr_mar_accounting_period_in_preferences = (By.XPATH, '//*[@id="PREF_1-option-1" or text()="Jan - Dec"]')
        self.click_Books_beigning_from_in_preferences_in_create_org = (By.XPATH,'//input[@name="booksBeginningFrom" or @id="PREF_4"]')
        self.click_on_currency_symbol_dropdown = (By.XPATH,'(//*[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[4]')

    def Click_on_new_organisation(self):
        self.driver.find_element(*self.click_on_new_organisation).click()

    def Enter_legal_name_in_primary_details(self, legalname):
        self.driver.find_element(*self.enter_legal_name_in_primary_details).send_keys(legalname)

    def Enter_display_name_in_primary_details_in_new_organisation(self, displayname):
        self.driver.find_element(*self.enter_display_name_in_primary_details_in_new_organisation).send_keys(displayname)

    def Country_drop_down_in_primary_details_in_new_organisation(self):
        self.driver.find_element(*self.country_drop_down_in_primary_details_in_new_organisation).click()

    def Check_drop_down_scrolldown_in_country_drop_down(self):
        scrollDown = self.driver.find_element(*self.check_drop_down_scrolldown_in_country_drop_down)
        self.driver.execute_script("arguments[0].scrollIntoView();", scrollDown)

    def Check_drop_down_scrollup_in_country_drop_down(self):
        scrollUp = self.driver.find_element(*self.check_drop_down_scrollup_in_country_drop_down)
        self.driver.execute_script("arguments[0].scrollIntoView();", scrollUp)

    def Select_element_in_country_drop_down_in_primary_details_in_new_organisation(self):
        self.driver.find_element(
            *self.select_element_in_country_drop_down_in_primary_details_in_new_organisation).click()

    def Enter_gstin_no_in_primary_details(self, GstInNo):
        self.driver.find_element(*self.enter_gstin_no_in_primary_details).send_keys(GstInNo)

    def Click_incorporate_dropdown_in_primary_details(self):
        self.driver.find_element(*self.click_incorporate_dropdown_in_primary_details).click()

    def Check_incorporate_scrolldown_by_others_in_primary_details(self):
        scrollDown = self.driver.find_element(*self.check_incorporate_scrolldown_by_others_in_primary_details)
        self.driver.execute_script("arguments[0].scrollIntoView();", scrollDown)

    def Check_incorporate_scrollUp_by_foreignCompany_in_primary_details(self):
        scrollUp = self.driver.find_element(*self.check_incorporate_scrollUp_by_foreignCompany_in_primary_details)
        self.driver.execute_script("arguments[0].scrollIntoView();", scrollUp)

    def Check_incorporate_element_in_primary_details(self):
        self.driver.find_element(*self.check_incorporate_element_in_primary_details).click()

    def Enter_email_address_in_primary_details_in_create_organisation(self, Email):
        self.driver.find_element(*self.enter_email_address_in_primary_details_in_create_organisation).send_keys(Email)

    def Click_on_AddAddress_in_primary_details_in_create_organisation(self):
        self.driver.find_element(*self.click_on_AddAddress_in_primary_details_in_create_organisation).click()

    # -1 refers to last window handle
    def Click_AddNew_in_AddAddress_in_primary_details_in_new_org(self):
        switchingToPopUpWindow = self.driver.window_handles[-1]
        self.driver.switch_to.window(switchingToPopUpWindow)
        self.driver.find_element(*self.click_AddNew_in_AddAddress_in_primary_details_in_new_org).click()

    def Enter_title_in_AddAddress_in_primary_details_in_new_org(self, AddAddressTitle):
        self.driver.find_element(*self.enter_title_in_AddAddress_in_primary_details_in_new_org).send_keys(
            AddAddressTitle)

    def Enter_city_in_AddAddress_in_primary_details_in_new_org(self, AddAddressCity):
        self.driver.find_element(*self.enter_city_in_AddAddress_in_primary_details_in_new_org).send_keys(AddAddressCity)

    def Select_state_in_AddAddress_in_primary_details_in_new_org(self):
        self.driver.find_element(*self.select_state_in_AddAddress_in_primary_details_in_new_org).click()

    def Check_statebutton_scrolldown_dropdown_in_AddAddress_in_primary_details_in_new_org(self):
        scrollDown = self.driver.find_element(
            *self.check_statebutton_scrolldown_dropdown_in_AddAddress_in_primary_details_in_new_org)
        self.driver.execute_script("arguments[0].scrollIntoView();", scrollDown)

    def Check_statebutton_scrollup_dropdown_in_AddAddress_in_primary_details_in_new_org(self):
        scrollUp = self.driver.find_element(
            *self.check_statebutton_scrollup_dropdown_in_AddAddress_in_primary_details_in_new_org)
        self.driver.execute_script("arguments[0].scrollIntoView();", scrollUp)

    def Check_element_in_statebutton_in_AddAddress_in_primary_details_in_new_org(self):
        self.driver.find_element(*self.check_element_in_statebutton_in_AddAddress_in_primary_details_in_new_org).click()

    def Enter_address_in_addaddress_in_primary_details_in_new_org(self, AddressInAddAddress):
        self.driver.find_element(*self.enter_address_in_addaddress_in_primary_details_in_new_org).send_keys(
            AddressInAddAddress)

    def Enter_pincode_in_AddAddress_in_primary_details_in_new_org(self, pincodeInAddAddress):
        self.driver.find_element(*self.enter_pincode_in_AddAddress_in_primary_details_in_new_org).send_keys(
            pincodeInAddAddress)

    def Enter_phoneno_in_AddAddress_in_primary_details_in_new_org(self, phoneNoAddAddress):
        self.driver.find_element(*self.enter_phoneno_in_AddAddress_in_primary_details_in_new_org).send_keys(
            phoneNoAddAddress)

    def Click_closebutton_in_AddAddress_in_primary_details_in_new_org(self):
        self.driver.find_element(*self.click_closebutton_in_AddAddress_in_primary_details_in_new_org).click()

    def Click_closebutton_in_address_in_AddAddress_in_primary_details_in_new_org(self):
        self.driver.find_element(*self.click_closebutton_in_address_in_AddAddress_in_primary_details_in_new_org).click()

    def Click_on_Additional_details_preferences_in_create_organisation(self):
        self.driver.find_element(*self.click_on_Additional_details_preferences_in_create_organisation).click()

    def Click_on_Apr_mar_accounting_period_in_preferences(self):
        switchingToPopUpWindow = self.driver.window_handles[-1]
        self.driver.switch_to.window(switchingToPopUpWindow)
        self.driver.find_element(*self.click_on_Apr_mar_accounting_period_in_preferences).click()

    def Click_Books_beigning_from_in_preferences_in_create_org(self,preferencesDate):
        Date = self.driver.find_element(*self.click_Books_beigning_from_in_preferences_in_create_org)
        Date.send_keys(Keys.CONTROL + "a")
        Date.send_keys(Keys.DELETE)
        Date.send_keys(preferencesDate)

    def Click_on_currency_symbol_dropdown(self):
        self.driver.find_element(*self.click_on_currency_symbol_dropdown).click()

