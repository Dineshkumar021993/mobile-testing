from pages.desktop.New_sundry_creditors_create_ledger import LoginPage, CreateLedgersMainPage
from pages.desktop.purchase import RemainingPage


def test_successful_login(browser):
    # Initialize LoginPage
    login_page = LoginPage(browser)
    # Navigate to the login page

    login_page.enter_username()
    login_page.click_NextButton()
    login_page.enter_password()
    login_page.click_login_button()
    # sample
    Create_ledger = CreateLedgersMainPage(browser)
    Create_ledger.click_and_select_organisation_drop_down()
    Create_ledger.Click_CreateButton_On_MainPage()


def test_remaining_page(browser):
    remaining_page = RemainingPage(browser)
    remaining_page.click_on_accounting_vouchers()
    remaining_page.check_boxes_checking()
    remaining_page.find_gap()
    remaining_page.voucher_no_series()
