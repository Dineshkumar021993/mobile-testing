from pages.desktop.New_sundry_creditors_create_ledger import LoginPage
from pages.desktop.countinous_click_dropdown import ContinousDropDown


def test_successful_login(browser):
    # Initialize LoginPage
    login_page = LoginPage(browser)
    # Navigate to the login page
    login_page.enter_username()
    login_page.click_NextButton()
    login_page.enter_password()
    login_page.click_login_button()


def test_continous_drop_down(browser):
    ContinousDropDowns = ContinousDropDown(browser)
    ContinousDropDowns.click_and_select_organisation_drop_down()
    ContinousDropDowns.Click_CreateButton_On_MainPage()
    ContinousDropDowns.Click_masters_in_create_ledger()
    ContinousDropDowns.Click_ledgers_button()
    ContinousDropDowns.select_sundry_creditors_under_group()
    ContinousDropDowns.check_registration_type()
    # ContinousDropDowns.description_text_area_extension()
