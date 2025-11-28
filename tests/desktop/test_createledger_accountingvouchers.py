import pytest
import allure
import time

from pages.desktop.createledger_accountingvouchers import LoginPage
from pages.desktop.createledger_accountingvouchers import CreateLedgerAccountingVouchers
from selenium.common.exceptions import StaleElementReferenceException, NoSuchElementException, TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

LOGIN_PAGE_URL = "https://kitaabdev.finsights.biz/#/login"


def highlight_element(browser, locator):
    """Highlights a web element by changing its border and background color."""
    element = browser.find_element(*locator)  # Find the element using the locator
    for _ in range(2):
        # Highlight by changing border and background color
        browser.execute_script(
            "arguments[0].style.border='3px solid red'; arguments[0].style.backgroundColor='yellow';",
            element)
        time.sleep(1)
        # Remove the highlight by resetting styles
        browser.execute_script("arguments[0].style.border=''; arguments[0].style.backgroundColor='';", element)


@allure.severity(allure.severity_level.NORMAL)
# Test case for successful login
@pytest.mark.parametrize("username, password", [("devuser@lotusinsights.in", "Dev@123")])
def test_successful_login(browser, username, password):
    # Initialize LoginPage
    login_page = LoginPage(browser)

    # Navigate to the login page
    browser.get(LOGIN_PAGE_URL)

    login_page.enter_username(username)
    login_page.click_NextButton()
    login_page.enter_password(password)
    login_page.click_login_button()

    time.sleep(5)


Test_parameters = [{"name": "dinesh", "date": "01-10-2022"}, ]


@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize("params", Test_parameters)
def test_Accounting_vouchers_in_create_Ledger(browser, params):
    AccountingvouchersonMaincreateledger = CreateLedgerAccountingVouchers(browser)

    AccountingvouchersonMaincreateledger.Click_CreateButton_On_MainPage()
    highlight_element(browser, AccountingvouchersonMaincreateledger.click_CreateButton_On_MainPage)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="click_CreateButton_On_MainPage",
                  attachment_type=allure.attachment_type.PNG)

    # click on Accounting voucher button:
    AccountingvouchersonMaincreateledger.Click_on_Accounting_vouchers_on_createledger()
    highlight_element(browser, AccountingvouchersonMaincreateledger.click_on_Accounting_vouchers_on_createledger)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="click_on_Accounting_vouchers_on_createledger",
                  attachment_type=allure.attachment_type.PNG)

    # click on sales-button on accounting-vouchers:
    AccountingvouchersonMaincreateledger.Click_on_Accounting_vouchers_sales_on_createledger()
    highlight_element(browser,
                      AccountingvouchersonMaincreateledger.click_on_Accounting_vouchers_sales_on_createledger)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="click_on_Accounting_vouchers_sales_on_createledger",
                  attachment_type=allure.attachment_type.PNG)

    # click on customerDetails dropdown:
    AccountingvouchersonMaincreateledger.Click_on_customerDetails_dropdown_on_createledger()
    highlight_element(browser,
                      AccountingvouchersonMaincreateledger.click_on_customerDetails_dropdown_on_createledger)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="click_on_customerDetails_dropdown_on_createledger",
                  attachment_type=allure.attachment_type.PNG)

    # check scrolldown in customer-details dropdown:
    AccountingvouchersonMaincreateledger.Scrolldown_on_customerDetails_dropdown_on_createledger()
    highlight_element(browser,
                      AccountingvouchersonMaincreateledger.scrollDown_on_customerDetails_dropdown_on_createledger)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="scrolldown_on_customerDetails_dropdown_on_createledger",
                  attachment_type=allure.attachment_type.PNG)

    # check scrollUp in customer-details dropdown:
    AccountingvouchersonMaincreateledger.ScrollUp_on_customerDetails_dropdown_on_createledger()
    highlight_element(browser,
                      AccountingvouchersonMaincreateledger.scrollUp_on_customerDetails_dropdown_on_createledger)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="scrollUp_on_customerDetails_dropdown_on_createledger",
                  attachment_type=allure.attachment_type.PNG)

    # check element in customer-details dropdown:
    AccountingvouchersonMaincreateledger.Check_element_on_customerDetails_dropdown_on_createledger()
    highlight_element(browser,
                      AccountingvouchersonMaincreateledger.check_element_on_customerDetails_dropdown_on_createledger)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="check_element_on_customerDetails_dropdown_on_createledger",
                  attachment_type=allure.attachment_type.PNG)

    # click on 3buttons in customer-details:
    AccountingvouchersonMaincreateledger.Click_on_3buttons_on_customerDetails()
    highlight_element(browser,
                      AccountingvouchersonMaincreateledger.click_on_3buttons_on_customerDetails)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="click_on_3buttons_on_customerDetails",
                  attachment_type=allure.attachment_type.PNG)

    # click_on_3buttons_BillAllocations_on_customerDetails

    AccountingvouchersonMaincreateledger.Click_on_3buttons_BillAllocations_on_customerDetails()
    highlight_element(browser,
                      AccountingvouchersonMaincreateledger.click_on_3buttons_BillAllocations_on_customerDetails)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="click_on_3buttons_BillAllocations_on_customerDetails",
                  attachment_type=allure.attachment_type.PNG)

    # click_on_3buttons_BillAllocations_selectButton_on_customerDetails
    AccountingvouchersonMaincreateledger.Click_on_3buttons_BillAllocations_selectButton_on_customerDetails()
    highlight_element(browser,
                      AccountingvouchersonMaincreateledger.click_on_3buttons_BillAllocations_selectButton_on_customerDetails)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(),
                  name="click_on_3buttons_BillAllocations_selectButton_on_customerDetails",
                  attachment_type=allure.attachment_type.PNG)

    # click_on_3buttons_BillAllocations_selectButton_yes_on_customerDetails
    AccountingvouchersonMaincreateledger.Click_on_3buttons_BillAllocations_selectButton_yes_on_customerDetails()
    highlight_element(browser,
                      AccountingvouchersonMaincreateledger.click_on_3buttons_BillAllocations_selectButton_yes_on_customerDetails)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(),
                  name="click_on_3buttons_BillAllocations_selectButton_yes_on_customerDetails",
                  attachment_type=allure.attachment_type.PNG)

    browser.close()
