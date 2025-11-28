import time
import allure
from selenium.webdriver.common.by import By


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
class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.click_search_box = (By.XPATH,
                                 '//input[@class="p-inputtext p-component search-bar-customm light-og-color form-control shadow-none"]')

        self.check_drop_down = (By.XPATH,
                                '(//span[@class="p-dropdown-label p-inputtext"]//following-sibling::div//child::span[@class="p-dropdown-trigger-icon p-clickable pi pi-chevron-down"])[1]')
        self.check_scroll_down_in_DropDown = (By.XPATH, '//div[text()="legal name"]')
        self.check_scroll_up_inDropDown = (
            By.XPATH, '//div[text()="Lotus Wireless Technologies India Pvt. Ltd -22-23"]')
        self.searchbar_In_dropdown = (
            By.XPATH,
            '//input[@class="p-inputtext p-component form-control h-40px shadow-none" and @placeholder="Search"]')
        self.click_newbutton_in_dropdown = (
            By.XPATH, '//button[@class="btn btn-outline-primary mt-0 font-size-12 btn-block b-r-3"]')
        # self.mahaveerbeauty_in_dropdown = (
        #     By.XPATH, '//div[text()="new org pref 1"]//parent::div//parent::li//following-sibling::li[1]//child::div//'
        #               'child::div[text()="MAHAVIR BEAUTY CENTER7b9c1f55-9d4d-4adf-b7ee-35e37f080858"]')
        self.Select_legal_name_in_newacc_in_dropdown = (By.ID, "PR_1")
        self.Select_display_name_in_newacc_in_dropdown = (By.ID, "PR_2")
        self.Select_dropdown_in_newacc_in_dropdown = (By.XPATH,
                                                      '(//div[@class="MuiAutocomplete-endAdornment css-2iz2x6"]//parent::button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[1]')
        self.Select_GSTIN_in_newacc_in_dropdown = (By.ID, "PR_4")
        self.Select_dropdown2_in_newacc_in_dropdown = (By.XPATH,
                                                       '(//div[@class="MuiAutocomplete-endAdornment css-2iz2x6"]//parent::button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[2]')
        self.Select_emailFeild_in_newacc_in_dropdown = (By.ID, "PR_6")
        self.click_preferences_in_newacc_in_dropdown = (By.ID, '//span[text()="ALT + 1"]')
        self.Select_AddAddress_in_newacc_in_dropdown = (By.ID, "ADDADRS")
        self.click_on_AddAddress_in_AddAddress_newacc_in_dropdown = (By.ID, "ADDRESS_NEW")
        self.click_on_AddAddress_in_AddAddressbuttonsTitle_in_dropdown = (By.ID, "ADD_1")
        self.click_on_AddAddress_in_AddAddressbuttonsCity_in_dropdown = (By.ID, "ADD_2")
        self.click_on_AddAddress_in_AddAddressbuttonsdropdown_in_dropdown = (
            By.XPATH, '(//div[@class="MuiAutocomplete-endAdornment css-2iz2x6"]'
                      '//child::button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[3]')
        self.click_on_AddAddress_in_AddAddressbuttonsAddress_in_dropdown = (By.ID, "ADD_4")
        self.click_on_AddAddress_in_AddAddressbuttonsPincode_in_dropdown = (By.NAME, "pincode")
        self.click_on_AddAddress_in_AddAddressbuttonsPhoneNo_in_dropdown = (By.ID, "ADD_6")
        self.click_on_AddAddress_in_AddAddressbuttonsClose_in_dropdown = (By.ID, "AUTH_CLS")
        self.click_on_close_on_Addressbutton_in_AddAddress_in_dropdown = (By.ID, "ADDRESS_CLS")
        self.click_on_preferencesbutton_in_Addorg_in_dropdown = (By.XPATH, '//span[text()="ALT + 1"]')
        self.Click_on_accountingperioddropdown_in_preferences = (By.XPATH,
                                                                 '(//div[@class="MuiAutocomplete-endAdornment css-2iz2x6"]//child::button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[3]')
        self.Click_on_accountingperioddropdown_in_preferencesSpecific = (By.XPATH, '//input[@value="Apr - Mar"]')
        self.Click_on_booksbeginningfrom_in_preferences = (By.ID, "PREF_4")
        self.Click_on_currency_in_preferences_in_neworg_in_dropdown = (By.XPATH,
                                                                       '(//div[@class="MuiAutocomplete-endAdornment css-2iz2x6"]//child::button[@class="MuiButtonBase-root MuiIconButton-root MuiIconButton-sizeMedium MuiAutocomplete-popupIndicator css-uge3vf"])[4]')

    def search_box_click(self):
        self.driver.find_element(*self.click_search_box).click()

    def search_box(self, search):
        self.driver.find_element(*self.click_search_box).send_keys(search)

    def check_dropdown(self):
        self.driver.find_element(*self.check_drop_down).click()

    def scrolling_down_dropdown(self):
        scrollDown = self.driver.find_element(*self.check_scroll_down_in_DropDown)
        self.driver.execute_script("arguments[0].scrollIntoView();", scrollDown)
        time.sleep(3)

    def check_scroll_up_in_DropDown(self):
        scrollUp = self.driver.find_element(*self.check_scroll_up_inDropDown)
        self.driver.execute_script("arguments[0].scrollIntoView();", scrollUp)
        time.sleep(3)

    def check_searchBox_in_dropdown(self, search):
        self.driver.find_element(*self.searchbar_In_dropdown).send_keys(search)

    def newButton_check_in_dropdown(self):
        self.driver.find_element(*self.click_newbutton_in_dropdown).click()

    def Select_legal_name_in_newAcc_in_dropdown(self, search1):
        self.driver.find_element(*self.Select_legal_name_in_newacc_in_dropdown).send_keys(search1)

    def Select_display_name_in_newAcc_in_dropdown(self, search2):
        self.driver.find_element(*self.Select_display_name_in_newacc_in_dropdown).send_keys(search2)

    def Select_dropdown_in_newAcc_in_dropdown(self):
        self.driver.find_element(*self.Select_dropdown_in_newacc_in_dropdown).click()

    def Select_GstIn_in_newacc_in_dropdown(self, search3):
        self.driver.find_element(*self.Select_GSTIN_in_newacc_in_dropdown).send_keys(search3)

    def Select_dropdown2_in_newAcc_in_dropdown(self):
        self.driver.find_element(*self.Select_dropdown2_in_newacc_in_dropdown).click()

    def Select_emailFeild_in_newAcc_in_dropdown(self, search4):
        self.driver.find_element(*self.Select_emailFeild_in_newacc_in_dropdown).send_keys(search4)

    def Select_ADDAddress_in_newacc_in_dropdown(self):
        self.driver.find_element(*self.Select_AddAddress_in_newacc_in_dropdown).click()

    def click_on_AddAddress_in_Addaddress_newacc_in_dropdown(self):
        switchingToPopUpWindowToADDAddress = self.driver.window_handles[-1]
        self.driver.switch_to.window(switchingToPopUpWindowToADDAddress)
        self.driver.find_element(*self.click_on_AddAddress_in_AddAddress_newacc_in_dropdown).click()

    def click_on_AddAddress_in_AddaddressbuttonsTitle_in_dropdown(self, search5):
        self.driver.find_element(*self.click_on_AddAddress_in_AddAddressbuttonsTitle_in_dropdown).send_keys(search5)

    def click_on_AddAddress_in_AddAddressbuttonscity_in_dropdown(self, search6):
        self.driver.find_element(*self.click_on_AddAddress_in_AddAddressbuttonsCity_in_dropdown).send_keys(search6)

    def click_on_AddAddress_in_Addaddressbuttonsdropdown_in_dropdown(self):
        self.driver.find_element(*self.click_on_AddAddress_in_AddAddressbuttonsdropdown_in_dropdown).click()

    def click_on_AddAddress_in_AddAddressbuttonsAddresss_in_dropdown(self, search7):
        self.driver.find_element(*self.click_on_AddAddress_in_AddAddressbuttonsAddress_in_dropdown).send_keys(search7)

    def click_on_AddAddress_in_AddAddressbuttonspincode_in_dropdown(self, search8):
        self.driver.find_element(*self.click_on_AddAddress_in_AddAddressbuttonsPincode_in_dropdown).send_keys(search8)

    def click_on_AddAddress_in_AddAddressbuttonsPhoneno_in_dropdown(self, search9):
        self.driver.find_element(*self.click_on_AddAddress_in_AddAddressbuttonsPhoneNo_in_dropdown).send_keys(search9)

    def click_on_AddAddress_in_AddAddressbuttonsClosedButton_in_dropdown(self):
        self.driver.find_element(*self.click_on_AddAddress_in_AddAddressbuttonsClose_in_dropdown).click()

    def click_on_close_on_Addressbutton_in_addAddress_in_dropdown(self):
        switchingToPopUpWindowTocloseAddressBar = self.driver.window_handles[-1]
        self.driver.switch_to.window(switchingToPopUpWindowTocloseAddressBar)
        self.driver.find_element(*self.click_on_close_on_Addressbutton_in_AddAddress_in_dropdown).click()

    def click_on_preferencesbutton_in_AddOrg_in_dropdown(self):
        self.driver.find_element(*self.click_on_preferencesbutton_in_Addorg_in_dropdown).click()

    def Click_on_accountingperioddropdownin_in_preferences(self):
        self.driver.find_element(*self.Click_on_accountingperioddropdown_in_preferences).click()

    def Click_on_accountingperioddropdown_in_preferencesSpecific(self):
        self.driver.find_element(*self.Click_on_accountingperioddropdown_in_preferencesSpecific).click()

    def Click_on_booksbeginningfrom_in_in_preferences(self, search10):
        self.driver.find_element(*self.Click_on_booksbeginningfrom_in_preferences).send_keys(search10)

    def Click_on_currency_in_preferences_in_newOrg_in_dropdown(self):
        self.driver.find_element(*self.Click_on_currency_in_preferences_in_neworg_in_dropdown).click()
