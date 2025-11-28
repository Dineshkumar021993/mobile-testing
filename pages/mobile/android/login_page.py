from appium.webdriver.common.mobileby import MobileBy


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.skipButton_locator = (MobileBy.XPATH, '//android.widget.Button[@content-desc="Skip"]')
        self.get_started_button_locator = (MobileBy.XPATH, '//android.widget.Button[@content-desc="Get Started"]')
        self.sign_button_locator = (MobileBy.XPATH, '//android.widget.Button[@content-desc=" Sign In"]')
        self.username_locator = (MobileBy.XPATH,
                                 "//android.widget.EditText[@index='3']")
        self.click_next = (MobileBy.XPATH, '//android.widget.Button[@content-desc="Next"]')
        self.password_locator = (MobileBy.XPATH, "//android.widget.EditText[@index='5']")
        self.login_button_locator = (MobileBy.XPATH, "//android.widget.Button[@content-desc='Sign In']")
        self.click_plus_button_locator = (MobileBy.XPATH, "//android.widget.Button[@index='4']")
        self.click_ledgers_locator = (MobileBy.XPATH, '//android.widget.ImageView[@content-desc="Ledgers"]')
        self.click_searchbox_in_createledger_locator = (MobileBy.XPATH, "//android.widget.EditText[@index='1']")
        self.click_group_locator = (MobileBy.ACCESSIBILITY_ID, 'Groups')
        self.click_loansLibiabity_in_groups_locator = (
            MobileBy.XPATH, "(//android.view.View[@content-desc='Loans (Liability)'])[1]")
        self.click_undergroup_dropdown_in_loanslibiality_in_groups_locator = (
            MobileBy.XPATH, "//android.widget.ImageView[@content-desc='Select' and @index='5']")
        self.click_income_undergroup_dropdown_in_loanslibiality_in_groups_locator = (
            MobileBy.ACCESSIBILITY_ID, "Income")
        self.click_export_in_loanslibiability_in_groups_locator = (MobileBy.ACCESSIBILITY_ID, 'Export')

    def click_skipButton(self):
        self.driver.find_element(*self.skipButton_locator).click()

    def click_get_started_button(self):
        self.driver.find_element(*self.get_started_button_locator).click()

    def click_signin_button(self):
        self.driver.find_element(*self.sign_button_locator).click()

    def enter_username(self, username):
        element = self.driver.find_element(*self.username_locator)
        element.click()
        element.send_keys(username)

    def Click_next(self):
        self.driver.find_element(*self.click_next).click()

    def enter_password(self, password):
        element = self.driver.find_element(*self.password_locator)
        element.click()
        element.send_keys(password)

    def click_login_button(self):
        self.driver.find_element(*self.login_button_locator).click()

    def click_plus_button(self):
        self.driver.find_element(*self.click_plus_button_locator).click()

    def click_ledgers(self):
        self.driver.find_element(*self.click_ledgers_locator).click()

    def click_searchbox_in_createledger(self, ledgername):
        Element = self.driver.find_element(*self.click_searchbox_in_createledger_locator)
        Element.click()
        Element.send_keys(ledgername)
        self.driver.hide_keyboard()

    def click_group(self):
        self.driver.find_element(*self.click_group_locator).click()

    def click_loansLibiabity_in_groups(self):
        self.driver.find_element(*self.click_loansLibiabity_in_groups_locator).click()

    def click_undergroup_dropdown_in_loanslibiality_in_groups(self):
        self.driver.find_element(*self.click_undergroup_dropdown_in_loanslibiality_in_groups_locator).click()

    def click_income_undergroup_dropdown_in_loanslibiality_in_groups(self):
        self.driver.find_element(*self.click_income_undergroup_dropdown_in_loanslibiality_in_groups_locator).click()

    def click_export_in_loanslibiability_in_groups(self):
        self.driver.find_element(*self.click_export_in_loanslibiability_in_groups_locator).click()
