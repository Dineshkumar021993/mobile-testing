import time

from pages.desktop.main_page import LoginPage
from pages.desktop.main_page import MainPage
import pytest
import allure

# Your login page URL
LOGIN_PAGE_URL = "https://kitaabdev.finsights.biz/#/login"


@allure.severity(allure.severity_level.CRITICAL)
# Test case for successful login
@pytest.mark.parametrize("username, password", [("devuser@lotusinsights.in", "Dev@123")])
def test_successful_login(browser, username, password):
    # Initialize LoginPage
    login_page = LoginPage(browser)

    # Navigate to the login page
    browser.get(LOGIN_PAGE_URL)

    # Enter valid username and password
    login_page.enter_username(username)
    allure.attach(browser.get_screenshot_as_png(), name="username", attachment_type=allure.attachment_type.PNG)
    login_page.click_NextButton()
    allure.attach(browser.get_screenshot_as_png(), name="next", attachment_type=allure.attachment_type.PNG)
    login_page.enter_password(password)
    allure.attach(browser.get_screenshot_as_png(), name="password", attachment_type=allure.attachment_type.PNG)
    login_page.click_login_button()
    allure.attach(browser.get_screenshot_as_png(), name="loginbutton", attachment_type=allure.attachment_type.PNG)


@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize("search", ["BALAJI STORES"])
def test_search_button(browser, search):
    mainpage_buttons = MainPage(browser)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="mainpage", attachment_type=allure.attachment_type.PNG)
    time.sleep(5)
    mainpage_buttons.search_box_click()
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="clickSearchBox", attachment_type=allure.attachment_type.PNG)
    time.sleep(5)
    mainpage_buttons.search_box(search)
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="EnterTextInSearchBox",
                  attachment_type=allure.attachment_type.PNG)
    time.sleep(5)


Test_parameters = [{"search": "BALAJI STORES", "search1": "Dinesh Pvt Ltd ...", "search2": "Dinesh Pvt Ltd ...",
                    "search3": "12345673455", "search4": "dineshkumar.pentakota@gmail.com", "search5": "dinesh",
                    "search6": "vishakapatnam", "search7": "DadiVerrunaiduStreet,Gavarapalem,Anakapalli",
                    "search8": "531001", "search9": "7842773980", "search10": "07/07/2022", }, ]


@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize("params", Test_parameters)
def test_drop_down(browser, params):
    mainpage_dropdown = MainPage(browser)
    time.sleep(5)
    mainpage_dropdown.check_dropdown()
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="checkDropDown", attachment_type=allure.attachment_type.PNG)
    # time.sleep(5)

    mainpage_dropdown.scrolling_down_dropdown()
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="scrollDownInDropDown",
    #               attachment_type=allure.attachment_type.PNG)
    # time.sleep(5)

    mainpage_dropdown.check_scroll_up_in_DropDown()
    time.sleep(5)
    # allure.attach(browser.get_screenshot_as_png(), name="scrollUpInDropDown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.check_searchBox_in_dropdown(params["search"])
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="check_searchBox_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.newButton_check_in_dropdown()
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="newButton_check_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.Select_legal_name_in_newAcc_in_dropdown(params["search1"])
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="Select_legal_name_in_newAcc_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.Select_display_name_in_newAcc_in_dropdown(params["search2"])
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="Select_display_name_in_newAcc_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.Select_dropdown_in_newAcc_in_dropdown()
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="Select_dropdown_in_newAcc_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.Select_GstIn_in_newacc_in_dropdown(params["search3"])
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="Select_dropdown_in_newAcc_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.Select_dropdown2_in_newAcc_in_dropdown()
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="Select_dropdown2_in_newAcc_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.Select_emailFeild_in_newAcc_in_dropdown(params["search4"])
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="Select_emailFeild_in_newAcc_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    # mainpage_dropdown.click_preferences_in_newAcc_in_dropdown()
    # time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="click_preferences_in_newAcc_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    # time.sleep(5)

    mainpage_dropdown.Select_ADDAddress_in_newacc_in_dropdown()
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="Select_ADDAddress_in_newacc_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.click_on_AddAddress_in_Addaddress_newacc_in_dropdown()
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="Select_ADDAddress_in_newacc_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.click_on_AddAddress_in_AddaddressbuttonsTitle_in_dropdown(params["search5"])
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="click_on_AddAddress_in_AddAddressbuttonsTitle_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.click_on_AddAddress_in_AddAddressbuttonscity_in_dropdown(params["search6"])
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="click_on_AddAddress_in_AddAddressbuttonscity_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.click_on_AddAddress_in_Addaddressbuttonsdropdown_in_dropdown()
    time.sleep(5)
    # allure.attach(browser.get_screenshot_as_png(), name="click_on_AddAddress_in_Addaddressbuttonsdropdown_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.click_on_AddAddress_in_AddAddressbuttonsAddresss_in_dropdown(params["search7"])
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="click_on_AddAddress_in_AddAddressbuttonsAddresss_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.click_on_AddAddress_in_AddAddressbuttonspincode_in_dropdown(params["search8"])
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="click_on_AddAddress_in_AddAddressbuttonspincode_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.click_on_AddAddress_in_AddAddressbuttonsPhoneno_in_dropdown(params["search9"])
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="click_on_AddAddress_in_AddAddressbuttonsPhoneno_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.click_on_AddAddress_in_AddAddressbuttonsClosedButton_in_dropdown()
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(),
    #               name="click_on_AddAddress_in_AddAddressbuttonsClosedButton_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.click_on_close_on_Addressbutton_in_addAddress_in_dropdown()
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="click_on_close_on_Addressbutton_in_addAddress_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.click_on_preferencesbutton_in_AddOrg_in_dropdown()
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="click_on_preferencesbutton_in_AddOrg_in_dropdown",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.Click_on_accountingperioddropdownin_in_preferences()
    time.sleep(3)
    # allure.attach(browser.get_screenshot_as_png(), name="Click_on_accountingperioddropdownin_in_preferences",
    #               attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.Click_on_accountingperioddropdown_in_preferencesSpecific()
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_accountingperioddropdown_in_preferencesSpecific",
                  attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.Click_on_booksbeginningfrom_in_in_preferences(params["search10"])
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_booksbeginningfrom_in_in_preferences",
                  attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    mainpage_dropdown.Click_on_currency_in_preferences_in_newOrg_in_dropdown()
    time.sleep(3)
    allure.attach(browser.get_screenshot_as_png(), name="Click_on_currency_in_preferences_in_newOrg_in_dropdown",
                  attachment_type=allure.attachment_type.PNG)
    time.sleep(5)

    browser.close()
