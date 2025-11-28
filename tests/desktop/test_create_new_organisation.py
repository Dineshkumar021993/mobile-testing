import pytest
import allure
import time

from pages.desktop.create_new_organisation import LoginPage
from pages.desktop.create_new_organisation import CreateNewOrganisation
from selenium.common.exceptions import StaleElementReferenceException, NoSuchElementException, TimeoutException, \
    ElementNotInteractableException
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


@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize("params", resources.Test_parameters)
def test_buttons_on_mainpage(browser, params):
    createNewOrganisation = CreateNewOrganisation(browser)
    try:
        createNewOrganisation.Click_on_new_organisation()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(createNewOrganisation.click_on_new_organisation))
        highlight_element(browser, createNewOrganisation.click_on_new_organisation)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="clickCreateButtonOnMainPage",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Enter_legal_name_in_primary_details(params["legalname"])
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(createNewOrganisation.enter_legal_name_in_primary_details))
        highlight_element(browser, createNewOrganisation.enter_legal_name_in_primary_details)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="enter_legal_name_in_primary_details",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Enter_display_name_in_primary_details_in_new_organisation(params["displayname"])
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(createNewOrganisation.enter_display_name_in_primary_details_in_new_organisation))
        highlight_element(browser, createNewOrganisation.enter_display_name_in_primary_details_in_new_organisation)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="enter_display_name_in_primary_details_in_new_organisation",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Country_drop_down_in_primary_details_in_new_organisation()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(createNewOrganisation.country_drop_down_in_primary_details_in_new_organisation))
        highlight_element(browser, createNewOrganisation.country_drop_down_in_primary_details_in_new_organisation)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="country_drop_down_in_primary_details_in_new_organisation",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Check_drop_down_scrolldown_in_country_drop_down()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.check_drop_down_scrolldown_in_country_drop_down))
        highlight_element(browser,
                          createNewOrganisation.check_drop_down_scrolldown_in_country_drop_down)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="check_drop_down_scrolldown_in_country_drop_down",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Check_drop_down_scrollup_in_country_drop_down()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.check_drop_down_scrollup_in_country_drop_down))
        highlight_element(browser,
                          createNewOrganisation.check_drop_down_scrollup_in_country_drop_down)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="check_drop_down_scrollup_in_country_drop_down",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Enter_gstin_no_in_primary_details(params["GstInNo"])
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.enter_gstin_no_in_primary_details))
        highlight_element(browser,
                          createNewOrganisation.enter_gstin_no_in_primary_details)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="enter_gstin_no_in_primary_details",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Click_incorporate_dropdown_in_primary_details()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.click_incorporate_dropdown_in_primary_details))
        highlight_element(browser,
                          createNewOrganisation.click_incorporate_dropdown_in_primary_details)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="click_incorporate_dropdown_in_primary_details",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Check_incorporate_scrolldown_by_others_in_primary_details()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.check_incorporate_scrolldown_by_others_in_primary_details))
        highlight_element(browser,
                          createNewOrganisation.check_incorporate_scrolldown_by_others_in_primary_details)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="check_incorporate_scrolldown_by_others_in_primary_details",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Check_incorporate_scrollUp_by_foreignCompany_in_primary_details()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.check_incorporate_scrollUp_by_foreignCompany_in_primary_details))
        highlight_element(browser,
                          createNewOrganisation.check_incorporate_scrollUp_by_foreignCompany_in_primary_details)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(),
    #               name="check_incorporate_scrollUp_by_foreignCompany_in_primary_details",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Check_incorporate_element_in_primary_details()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.check_incorporate_element_in_primary_details))
        highlight_element(browser,
                          createNewOrganisation.check_incorporate_element_in_primary_details)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="check_incorporate_element_in_primary_details",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Enter_email_address_in_primary_details_in_create_organisation(params["Email"])
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.enter_email_address_in_primary_details_in_create_organisation))
        highlight_element(browser,
                          createNewOrganisation.enter_email_address_in_primary_details_in_create_organisation)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="enter_email_address_in_primary_details_in_create_organisation",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Click_on_AddAddress_in_primary_details_in_create_organisation()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.click_on_AddAddress_in_primary_details_in_create_organisation))
        highlight_element(browser, createNewOrganisation.click_on_AddAddress_in_primary_details_in_create_organisation)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="click_on_AddAddress_in_primary_details_in_create_organisation",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Click_AddNew_in_AddAddress_in_primary_details_in_new_org()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(createNewOrganisation.click_AddNew_in_AddAddress_in_primary_details_in_new_org))
        highlight_element(browser, createNewOrganisation.click_AddNew_in_AddAddress_in_primary_details_in_new_org)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="click_AddNew_in_AddAddress_in_primary_details_in_new_org",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Enter_title_in_AddAddress_in_primary_details_in_new_org(params["AddAddressTitle"])
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(createNewOrganisation.enter_title_in_AddAddress_in_primary_details_in_new_org))
        highlight_element(browser, createNewOrganisation.enter_title_in_AddAddress_in_primary_details_in_new_org)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="enter_title_in_AddAddress_in_primary_details_in_new_org",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Enter_city_in_AddAddress_in_primary_details_in_new_org(params["AddAddressCity"])
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(createNewOrganisation.enter_city_in_AddAddress_in_primary_details_in_new_org))
        highlight_element(browser, createNewOrganisation.enter_city_in_AddAddress_in_primary_details_in_new_org)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="enter_city_in_AddAddress_in_primary_details_in_new_org",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Select_state_in_AddAddress_in_primary_details_in_new_org()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(createNewOrganisation.select_state_in_AddAddress_in_primary_details_in_new_org))
        highlight_element(browser, createNewOrganisation.select_state_in_AddAddress_in_primary_details_in_new_org)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="select_state_in_AddAddress_in_primary_details_in_new_org",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Check_statebutton_scrolldown_dropdown_in_AddAddress_in_primary_details_in_new_org()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.check_statebutton_scrolldown_dropdown_in_AddAddress_in_primary_details_in_new_org))
        highlight_element(browser,
                          createNewOrganisation.check_statebutton_scrolldown_dropdown_in_AddAddress_in_primary_details_in_new_org)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(),
    #               name="check_statebutton_scrolldown_dropdown_in_AddAddress_in_primary_details_in_new_org",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Check_statebutton_scrollup_dropdown_in_AddAddress_in_primary_details_in_new_org()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.check_statebutton_scrollup_dropdown_in_AddAddress_in_primary_details_in_new_org))
        highlight_element(browser,
                          createNewOrganisation.check_statebutton_scrollup_dropdown_in_AddAddress_in_primary_details_in_new_org)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(),
    #               name="check_statebutton_scrollup_dropdown_in_AddAddress_in_primary_details_in_new_org",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Check_element_in_statebutton_in_AddAddress_in_primary_details_in_new_org()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.check_element_in_statebutton_in_AddAddress_in_primary_details_in_new_org))
        highlight_element(browser,
                          createNewOrganisation.check_element_in_statebutton_in_AddAddress_in_primary_details_in_new_org)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(),
    #               name="check_element_in_statebutton_in_AddAddress_in_primary_details_in_new_org",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Enter_address_in_addaddress_in_primary_details_in_new_org(params["AddressInAddAddress"])
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(createNewOrganisation.enter_address_in_addaddress_in_primary_details_in_new_org))
        highlight_element(browser, createNewOrganisation.enter_address_in_addaddress_in_primary_details_in_new_org)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="enter_address_in_addaddress_in_primary_details_in_new_org",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Enter_pincode_in_AddAddress_in_primary_details_in_new_org(params["pincodeInAddAddress"])
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(createNewOrganisation.enter_pincode_in_AddAddress_in_primary_details_in_new_org))
        highlight_element(browser, createNewOrganisation.enter_pincode_in_AddAddress_in_primary_details_in_new_org)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="enter_pincode_in_AddAddress_in_primary_details_in_new_org",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Enter_phoneno_in_AddAddress_in_primary_details_in_new_org(params["phoneNoAddAddress"])
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(createNewOrganisation.enter_phoneno_in_AddAddress_in_primary_details_in_new_org))
        highlight_element(browser, createNewOrganisation.enter_phoneno_in_AddAddress_in_primary_details_in_new_org)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="enter_phoneno_in_AddAddress_in_primary_details_in_new_org",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Click_closebutton_in_AddAddress_in_primary_details_in_new_org()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.click_closebutton_in_AddAddress_in_primary_details_in_new_org))
        highlight_element(browser, createNewOrganisation.click_closebutton_in_AddAddress_in_primary_details_in_new_org)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="click_closebutton_in_AddAddress_in_primary_details_in_new_org",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Click_closebutton_in_address_in_AddAddress_in_primary_details_in_new_org()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.click_closebutton_in_address_in_AddAddress_in_primary_details_in_new_org))
        highlight_element(browser,
                          createNewOrganisation.click_closebutton_in_address_in_AddAddress_in_primary_details_in_new_org)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(),
    #               name="click_closebutton_in_address_in_AddAddress_in_primary_details_in_new_org",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Click_on_Additional_details_preferences_in_create_organisation()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.click_on_Additional_details_preferences_in_create_organisation))
        highlight_element(browser,
                          createNewOrganisation.click_on_Additional_details_preferences_in_create_organisation)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(),
    #               name="click_on_Additional_details_preferences_in_create_organisation",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Click_on_Apr_mar_accounting_period_in_preferences()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.click_on_Apr_mar_accounting_period_in_preferences))
        highlight_element(browser,
                          createNewOrganisation.click_on_Apr_mar_accounting_period_in_preferences)
    except (StaleElementReferenceException, TimeoutException, ElementNotInteractableException, NoSuchElementException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(),
    #               name="click_on_Apr_mar_accounting_period_in_preferences",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Click_Books_beigning_from_in_preferences_in_create_org(params["preferencesDate"])
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.click_Books_beigning_from_in_preferences_in_create_org))
        highlight_element(browser,
                          createNewOrganisation.click_Books_beigning_from_in_preferences_in_create_org)
    except (StaleElementReferenceException, TimeoutException, NoSuchElementException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(),
    #               name="click_Books_beigning_from_in_preferences_in_create_org",
    #               attachment_type=allure.attachment_type.PNG)

    try:
        createNewOrganisation.Click_on_currency_symbol_dropdown()
        WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable(
                createNewOrganisation.click_on_currency_symbol_dropdown))
        highlight_element(browser,
                          createNewOrganisation.click_on_currency_symbol_dropdown)
    except (StaleElementReferenceException, TimeoutException):
        pass
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(),
    #               name="click_on_currency_symbol_dropdown",
    #               attachment_type=allure.attachment_type.PNG)

    browser.close()
