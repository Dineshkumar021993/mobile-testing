import pytest
import allure
import time

from pages.desktop.MainPageCheckingDetails import LoginPage
from pages.desktop.MainPageCheckingDetails import createButtonOnMainPage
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


Test_parameters = [{"ledgername": "BALAJI STORES", "creditperiod": "10"}]


@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize("params", Test_parameters)
def test_buttons_on_mainpage(browser, params):
    CreateOnMainPage = createButtonOnMainPage(browser)

    CreateOnMainPage.ClickCreateButtonOnmainPage()
    WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable(CreateOnMainPage.clickCreateButtonOnMainPage))
    highlight_element(browser, CreateOnMainPage.clickCreateButtonOnMainPage)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="clickCreateButtonOnMainPage",
                  attachment_type=allure.attachment_type.PNG)

    CreateOnMainPage.Click_on_masters_on_clickbutton_mainpage()
    WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable(CreateOnMainPage.click_on_masters_on_clickbutton_mainpage))
    highlight_element(browser, CreateOnMainPage.click_on_masters_on_clickbutton_mainpage)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_masters_on_clickbutton_mainpage",
                  attachment_type=allure.attachment_type.PNG)

    CreateOnMainPage.Click_on_submoduleledgersinMasters_on_clickbutton_mainpage()
    WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable(CreateOnMainPage.click_on_submoduleledgersinMasters_on_clickbutton_mainpage))
    try:
        highlight_element(browser, CreateOnMainPage.click_on_submoduleledgersinMasters_on_clickbutton_mainpage)
    except StaleElementReferenceException:
        pass
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(),
                  name="CreateOnMainPage.Click_on_submoduleledgersinMasters_on_clickbutton_mainpage()",
                  attachment_type=allure.attachment_type.PNG)
    try:
        CreateOnMainPage.Click_on_ledgername_in_ledgers_clickbuttonmainpage(params["ledgername"])
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(CreateOnMainPage.click_on_ledgername_in_ledgers_clickbuttonmainpage))

        highlight_element(browser, CreateOnMainPage.click_on_ledgername_in_ledgers_clickbuttonmainpage)
    except StaleElementReferenceException:
        pass
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(),
                  name="CreateOnMainPage.Click_on_ledgername_in_ledgers_clickbuttonmainpage()",
                  attachment_type=allure.attachment_type.PNG)

    CreateOnMainPage.Click_on_undergroup_in_ledger_in_createpage()
    WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable(CreateOnMainPage.click_on_undergroup_in_ledger_in_createpage))
    highlight_element(browser, CreateOnMainPage.click_on_undergroup_in_ledger_in_createpage)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_undergroup_in_ledger_in_createpage",
                  attachment_type=allure.attachment_type.PNG)

    CreateOnMainPage.Click_on_undergroup_in_ledger_in_createpage1()
    WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable(CreateOnMainPage.click_on_undergroup_in_ledger_in_createpage))
    highlight_element(browser, CreateOnMainPage.click_on_undergroup_in_ledger_in_createpage)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_undergroup_in_ledger_in_createpage",
                  attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    try:
        CreateOnMainPage.Click_on_preferences_in_createLedger()
        time.sleep(3)
        allure.attach(browser.get_screenshot_as_png(), name="click_on_undergroup_in_ledger_in_createpage1",
                      attachment_type=allure.attachment_type.PNG)
        time.sleep(5)
    except NoSuchElementException as e:
        print(f"Element not found: {str(e)}")

    try:
        CreateOnMainPage.Click_on_preferences_insideOption_selectCurrency_in_createLedger()
        highlight_element(browser, CreateOnMainPage.click_on_preferences_insideOption_selectCurrency_in_createLedger)
        time.sleep(3)
        allure.attach(browser.get_screenshot_as_png(), name="Click_on_preferences_in_createLedger",
                      attachment_type=allure.attachment_type.PNG)
    except NoSuchElementException as e:
        print(f"Element not found: {str(e)}")
        time.sleep(10)

    try:
        CreateOnMainPage.Click_on_preferences_insideOption_selectCurrency_in_createLedger1()
        highlight_element(browser, CreateOnMainPage.click_on_preferences_insideOption_selectCurrency_in_createLedger1)
        time.sleep(3)
        allure.attach(browser.get_screenshot_as_png(),
                      name="Click_on_preferences_insideOption_selectCurrency_in_createLedger1",
                      attachment_type=allure.attachment_type.PNG)
        time.sleep(5)
    except NoSuchElementException as e:
        print(f"Element not found: {str(e)}")
    except TimeoutException as te:
        print(f"Timeout waiting for element: {str(te)}")
    else:
        pass

    try:
        CreateOnMainPage.Click_on_preferences_insideOption_selectMaintainBillByBill_in_createLedger()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                CreateOnMainPage.click_on_preferences_insideOption_selectMaintainBillByBill_in_createLedger))
        highlight_element(browser,
                          CreateOnMainPage.click_on_preferences_insideOption_selectMaintainBillByBill_in_createLedger)
        time.sleep(3)
        allure.attach(browser.get_screenshot_as_png(),
                      name="Click_on_preferences_insideOption_selectMaintainBillByBill_in_createLedger",
                      attachment_type=allure.attachment_type.PNG)
        time.sleep(5)
    except NoSuchElementException as e:
        print(f"Element not found: {str(e)}")
    except TimeoutException as te:
        print(f"Timeout waiting for element: {str(te)}")
    else:
        pass

    try:
        CreateOnMainPage.Click_on_preferences_insideOption_selectcreditperiod_in_createLedger(params["creditperiod"])
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                CreateOnMainPage.click_on_preferences_insideOption_selectcreditperiod_in_createLedger))
        highlight_element(browser,
                          CreateOnMainPage.click_on_preferences_insideOption_selectcreditperiod_in_createLedger)
        time.sleep(3)
        allure.attach(browser.get_screenshot_as_png(),
                      name="Click_on_preferences_insideOption_selectcreditperiod_in_createLedger",
                      attachment_type=allure.attachment_type.PNG)

    except NoSuchElementException as e:
        print(f"Element not found: {str(e)}")
    except TimeoutException as te:
        print(f"Timeout waiting for element: {str(te)}")

    try:
        CreateOnMainPage.Click_on_invertoryvaluesaffected_in_preferences_in_createledger()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                CreateOnMainPage.click_on_invertoryvaluesaffected_in_preferences_in_createledger))
        highlight_element(browser, CreateOnMainPage.click_on_invertoryvaluesaffected_in_preferences_in_createledger)
        time.sleep(3)
        allure.attach(browser.get_screenshot_as_png(),
                      name="Click_on_invertoryvaluesaffected_in_preferences_in_createledger",
                      attachment_type=allure.attachment_type.PNG)

    except NoSuchElementException as e:
        print(f"Element not found: {str(e)}")
    except TimeoutException as te:
        print(f"Timeout waiting for element: {str(te)}")

    CreateOnMainPage.Click_on_costcentersapplicable_in_preferences_in_createledger()
    WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable(
            CreateOnMainPage.click_on_costcentersapplicable_in_preferences_in_createledger))
    try:
        highlight_element(browser, CreateOnMainPage.click_on_costcentersapplicable_in_preferences_in_createledger)
    except StaleElementReferenceException:
        pass
    time.sleep(3)
    try:
        allure.attach(browser.get_screenshot_as_png(),
                      name="Click_on_costcentersapplicable_in_preferences_in_createledger",
                      attachment_type=allure.attachment_type.PNG)
    except NoSuchElementException as e:
        print(f"Element not found: {str(e)}")
    except TimeoutException as te:
        print(f"Timeout waiting for element: {str(te)}")

    try:
        CreateOnMainPage.Click_on_treat_as_dutiesandtaxes_dropdown_in_preferences_in_createledger()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                CreateOnMainPage.click_on_treat_as_dutiesandtaxes_dropdown_in_preferences_in_createledger))
        highlight_element(browser,
                          CreateOnMainPage.click_on_treat_as_dutiesandtaxes_dropdown_in_preferences_in_createledger)
        time.sleep(3)
        allure.attach(browser.get_screenshot_as_png(),
                      name="Click_on_costcentersapplicable_in_preferences_in_createledger",
                      attachment_type=allure.attachment_type.PNG)
        time.sleep(5)

    except NoSuchElementException as e:
        print(f"Element not found: {str(e)}")
    except TimeoutException as te:
        print(f"Timeout waiting for element: {str(te)}")
    else:
        pass

    try:
        CreateOnMainPage.Click_on_treat_as_dutiesandtaxes_dropdown_selectApplicable_in_preferences_in_createledger()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                CreateOnMainPage.click_on_treat_as_dutiesandtaxes_dropdown_selectApplicable_in_preferences_in_createledger))
        highlight_element(browser,
                          CreateOnMainPage.click_on_treat_as_dutiesandtaxes_dropdown_selectApplicable_in_preferences_in_createledger)
        time.sleep(3)
        allure.attach(browser.get_screenshot_as_png(),
                      name="click_on_treat_as_dutiesandtaxes_dropdown_selectApplicable_in_preferences_in_createledger",
                      attachment_type=allure.attachment_type.PNG)
        time.sleep(5)

    except NoSuchElementException as e:
        print(f"Element not found: {str(e)}")
    except TimeoutException as te:
        print(f"Timeout waiting for element: {str(te)}")
    else:
        pass

    try:
        CreateOnMainPage.Click_on_IntrestCalculation_in_preferences_in_createledger()
        WebDriverWait(browser, 20).until(
            EC.element_to_be_clickable(
                CreateOnMainPage.click_on_IntrestCalculation_in_preferences_in_createledger))
        highlight_element(browser,
                          CreateOnMainPage.click_on_IntrestCalculation_in_preferences_in_createledger)
        time.sleep(3)
        allure.attach(browser.get_screenshot_as_png(),
                      name="click_on_IntrestCalculation_in_preferences_in_createledger",
                      attachment_type=allure.attachment_type.PNG)
        time.sleep(5)
    except NoSuchElementException as e:
        print(f"Element not found: {str(e)}")
    except TimeoutException as te:
        print(f"Timeout waiting for element: {str(te)}")
    else:
        pass

    try:
        CreateOnMainPage.Click_on_Intrestparameters_in_preferences_in_createledger()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                CreateOnMainPage.click_on_Intrestparameters_in_preferences_in_createledger))
        highlight_element(browser,
                          CreateOnMainPage.click_on_Intrestparameters_in_preferences_in_createledger)
        time.sleep(3)
        allure.attach(browser.get_screenshot_as_png(),
                      name="click_on_Intrestparameters_in_preferences_in_createledger",
                      attachment_type=allure.attachment_type.PNG)

    except NoSuchElementException as e:
        print(f"Element not found: {str(e)}")
    except TimeoutException as te:
        print(f"Timeout waiting for element: {str(te)}")
    else:
        pass

    try:
        CreateOnMainPage.Click_on_Intrestparameters_overrideparamerers_in_preferences_in_createledger()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                CreateOnMainPage.click_on_Intrestparameters_overrideparamerers_in_preferences_in_createledger))
        highlight_element(browser,
                          CreateOnMainPage.click_on_Intrestparameters_overrideparamerers_in_preferences_in_createledger)
        time.sleep(3)
        allure.attach(browser.get_screenshot_as_png(),
                      name="click_on_Intrestparameters_overrideparamerers_in_preferences_in_createledger",
                      attachment_type=allure.attachment_type.PNG)

    except NoSuchElementException as e:
        print(f"Element not found: {str(e)}")

    try:
        CreateOnMainPage.Click_on_Intrestparameters_overrideparamerers_click_in_preferences_in_createledger()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                CreateOnMainPage.click_on_Intrestparameters_overrideparamerers_click_in_preferences_in_createledger))
        highlight_element(browser,
                          CreateOnMainPage.click_on_Intrestparameters_overrideparamerers_click_in_preferences_in_createledger)
        time.sleep(3)
        allure.attach(browser.get_screenshot_as_png(),
                      name="click_on_Intrestparameters_overrideparamerers_click_in_preferences_in_createledger",
                      attachment_type=allure.attachment_type.PNG)

    except NoSuchElementException as e:
        print(f"Element not found: {str(e)}")

    try:
        CreateOnMainPage.Click_on_Intrestparameters_overrideAdvancedparamerers_click_in_preferences_in_createledger()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                CreateOnMainPage.click_on_Intrestparameters_overrideAdvancedparamerers_click_in_preferences_in_createledger))
        highlight_element(browser,
                          CreateOnMainPage.click_on_Intrestparameters_overrideAdvancedparamerers_click_in_preferences_in_createledger)
        time.sleep(3)
        allure.attach(browser.get_screenshot_as_png(),
                      name="click_on_Intrestparameters_overrideAdvancedparamerers_click_in_preferences_in_createledger",
                      attachment_type=allure.attachment_type.PNG)

    except NoSuchElementException as e:
        print(f"Element not found: {str(e)}")

    try:
        CreateOnMainPage.Click_on_Intrestparameters_overrideAdvancedparamerers_click_No_in_preferences_in_createledger()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                CreateOnMainPage.click_on_Intrestparameters_overrideAdvancedparamerers_click_No_in_preferences_in_createledger))
        highlight_element(browser,
                          CreateOnMainPage.click_on_Intrestparameters_overrideAdvancedparamerers_click_No_in_preferences_in_createledger)
        time.sleep(3)
        allure.attach(browser.get_screenshot_as_png(),
                      name="click_on_Intrestparameters_overrideAdvancedparamerers_click_No_in_preferences_in_createledger",
                      attachment_type=allure.attachment_type.PNG)
        time.sleep(5)

    except NoSuchElementException as e:
        print(f"Element not found: {str(e)}")



    browser.close()
