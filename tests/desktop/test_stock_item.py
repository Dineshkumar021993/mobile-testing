import allure
import time

from pages.desktop.New_stock_item import LoginPage, StockItemMainPage, hidden_items, AdditionalDetails,Statutory


def test_successful_login(browser):
    # Initialize LoginPage
    login_page = LoginPage(browser)
    # Navigate to the login page

    login_page.enter_username()
    login_page.click_NextButton()
    login_page.enter_password()
    login_page.click_login_button()
    # sample
    Create_stock_item = StockItemMainPage(browser)
    Create_stock_item.click_and_select_organisation_drop_down()
    # Create_stock_item.Click_CreateButton_On_MainPage()
    # Create_stock_item.Click_on_inventory_button()
    # Create_stock_item.click_on_stock_item_button()
    # sample


def test_stock_item_main_page(browser):
    stock_item_main_page = StockItemMainPage(browser)
    stock_item_main_page.click_and_select_organisation_drop_down()
    stock_item_main_page.Click_CreateButton_On_MainPage()
    stock_item_main_page.Click_on_inventory_button()
    stock_item_main_page.click_on_stock_item_button()
    stock_item_main_page.enter_name_placeholder_and_empty_error_msg()
    stock_item_main_page.duplicate_name_checking_in_enter_name_input_feild()
    stock_item_main_page.reenter_name_in_name_feild()
    stock_item_main_page.check_placeholder_and_default_value()
    stock_item_main_page.check_empty_error_msg_in_under_group_feild()
    stock_item_main_page.undergroup_continous_elements_click()
    stock_item_main_page.check_create_button()
    stock_item_main_page.click_on_save_button()
    stock_item_main_page.click_on_cancel_button()
    stock_item_main_page.stock_category_placeholder_and_default_value()
    stock_item_main_page.stock_category_list_continous_click()
    stock_item_main_page.click_create_button_stock_category()
    stock_item_main_page.reclick_on_create_button_for_stock_category()
    stock_item_main_page.compare_lists_in_stock_category()
    stock_item_main_page.units_feild()
    stock_item_main_page.tooltip_and_click()
    stock_item_main_page.compare_unit_list()
    stock_item_main_page.create_button_stock_unit()
    stock_item_main_page.check_default_value_after_save()
    stock_item_main_page.stock_unit_compound()


def test_hidden_icon(browser):
    stock_item_hidden = hidden_items(browser)
    stock_item_hidden.check_additional_feilds_when_not_applicable_is_selected()
    stock_item_hidden.statutory()
    stock_item_hidden.standard_rates()
    stock_item_hidden.opening_balance()

def test_additional_details(browser):
    Additional_details = AdditionalDetails(browser)
    Additional_details.click_hidden_icon()
    Additional_details.alias_part_no_description_Notes()
    Additional_details.alias_input_feild()
    Additional_details.part_number_all_validations()
    Additional_details.description_feild()
    Additional_details.Notes()
    Additional_details.click_on_preferences_addtional_feild()
    Additional_details.features_costing_method()
    Additional_details.market_valuation_method()
    Additional_details.click_all_check_boxes_in_features()
    Additional_details.check_box_texts()
    Additional_details.check_alternative_units()
    Additional_details.alternative_units_input_feild_locators()


def test_statutory(browser):
    Additional_details = Statutory(browser)
    Additional_details.select_nos_in_units()
    Additional_details.check_toggle_button_unselected()





