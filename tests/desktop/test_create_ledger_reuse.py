from pages.desktop.ledgers_reuse import LoginPageAndMainpage, sundry_creditors_main_page, stock_item_main_page


def test_sundry_creditors(browser):
    # Initialize LoginPage
    login_page = LoginPageAndMainpage(browser)
    login_page.enter_username()
    login_page.click_NextButton()
    login_page.enter_password()
    login_page.click_login_button()
    # main page
    Create_ledger_Sundry_creditors_main_page = sundry_creditors_main_page(browser)
    Create_ledger_Sundry_creditors_main_page.click_and_select_organisation_drop_down()
    Create_ledger_Sundry_creditors_main_page.Click_CreateButton_On_MainPage()
    Create_ledger_Sundry_creditors_main_page.Click_masters_in_create_ledger()
    Create_ledger_Sundry_creditors_main_page.Click_ledgers_button()
    Create_ledger_Sundry_creditors_main_page.ledger_name_input_feild_placeholder()
    Create_ledger_Sundry_creditors_main_page.ledger_name_input_feild_emptyfeild_error()
    Create_ledger_Sundry_creditors_main_page.special_alphanumeric_and_duplicate_entry_checking()
    Create_ledger_Sundry_creditors_main_page.check_create_button_available_in_undergroup_drop_down()
    Create_ledger_Sundry_creditors_main_page.reclick_on_create_to_return_to_main_page()
    Create_ledger_Sundry_creditors_main_page.unclick_alias_check_box()
    Create_ledger_Sundry_creditors_main_page.under_group_placeholder_empty_message_error()
    Create_ledger_Sundry_creditors_main_page.select_sundry_creditors_under_group()


def test_stock_item(browser):
    # Initialize LoginPage
    login_page = LoginPageAndMainpage(browser)
    login_page.enter_username()
    login_page.click_NextButton()
    login_page.enter_password()
    login_page.click_login_button()
    # main page
    stock_item_main_pages = stock_item_main_page(browser)
    stock_item_main_pages.click_and_select_organisation_drop_down()
    stock_item_main_pages.Click_CreateButton_On_MainPage()
    stock_item_main_pages.Click_on_inventory_button()
    stock_item_main_pages.click_on_stock_item_button()
    stock_item_main_pages.enter_name_placeholder_and_empty_error_msg()
    stock_item_main_pages.duplicate_name_checking_in_enter_name_input_feild()
    stock_item_main_pages.reenter_name_in_name_feild()
    stock_item_main_pages.check_placeholder_and_default_value()
    stock_item_main_pages.check_empty_error_msg_in_under_group_feild()
    stock_item_main_pages.undergroup_continous_elements_click()
    stock_item_main_pages.check_create_button()
    stock_item_main_pages.click_on_save_button()
    stock_item_main_pages.click_on_cancel_button()
    stock_item_main_pages.stock_category_placeholder_and_default_value()
    stock_item_main_pages.stock_category_list_continous_click()
    stock_item_main_pages.click_create_button_stock_category()
    stock_item_main_pages.reclick_on_create_button_for_stock_category()
    stock_item_main_pages.compare_lists_in_stock_category()
    stock_item_main_pages.units_feild()
    stock_item_main_pages.tooltip_and_click()
    stock_item_main_pages.compare_unit_list()
    stock_item_main_pages.create_button_stock_unit()
    stock_item_main_pages.check_default_value_after_save()
    stock_item_main_pages.stock_unit_compound()
