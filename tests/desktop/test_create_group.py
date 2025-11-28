import time

import pytest

from pages.desktop.createGroup import CreateGroup
from pages.desktop.createGroup import LoginPage


@pytest.mark.parametrize("username, password", [("devuser@lotusinsights.in", "Dev@123")])
def test_successful_login(browser, username, password):
    # Initialize LoginPage
    login_page = LoginPage(browser)
    # browser.implicitly_wait(5)
    # Navigate to the login page
    # browser.get(LOGIN_PAGE_URL)

    login_page.enter_username(username)
    time.sleep(2)
    login_page.click_NextButton()
    time.sleep(2)
    login_page.enter_password(password)
    time.sleep(2)
    login_page.click_login_button()
    time.sleep(5)


@pytest.mark.parametrize("emptyvalue, expected_validation_message, text",
                         [("    ", "This filed is required", "dinesh123!@##")])
def test_click_on_groups(browser, emptyvalue, expected_validation_message, text):
    createongroups = CreateGroup(browser)

    createongroups.print_toast_message()
    time.sleep(5)

    createongroups.select_organisation_in_drop_down()
    time.sleep(5)

    createongroups.click_on_new_org_data_dropdown()
    time.sleep(5)

    createongroups.click_on_create_button()
    time.sleep(5)

    createongroups.Click_on_masters()
    time.sleep(5)

    createongroups.Click_on_groups()
    time.sleep(5)

    createongroups.Check_mandatory_star()
    time.sleep(10)

    createongroups.check_place_holder_is_there_or_not()
    time.sleep(10)

    createongroups.check_validation_text(emptyvalue, expected_validation_message)
    time.sleep(3)

    createongroups.check_alpha_numeric_special_characters(text)
    time.sleep(5)

    # createongroups.enter_text_in_under_group_feild()
    # time.sleep(5)

    createongroups.check_validations_in_statutory_regarding_to_under_group_selection()
    time.sleep(5)

    createongroups.click_on_Gst_toggle_in_statutory()
    time.sleep(5)