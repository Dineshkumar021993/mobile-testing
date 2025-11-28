# import testlink
#
# from pages.desktop.New_bankod_createledger import KitaabLoginPage
# from testlink import TestlinkAPIClient as TLAPIClient, TestLinkHelper as TLHelper
#
#
# # TestLink API configuration
# TESTLINK_API_URL = "http://localhost/testlink/testlink/index.php"
# # TESTLINK_API_URL = "http://localhost:8085/testlink/testlink/lib/api/xmlrpc/v1/xmlrpc.php"
# TESTLINK_API_KEY = "61d7a5645cc64f946ec9d9d2acb95abc"
# TEST_PROJECT_NAME = "KITAAB Testing create Ledgers for all groups"
# TEST_PLAN_NAME = "kitaab Test plan"
# BUILD_NAME = "kitaab 0.0.53.exe"
# TEST_CASE_ID = "K-CL-3"
#
# tl_helper = TLHelper(TESTLINK_API_URL, TESTLINK_API_KEY)
# tlc = tl_helper.connect(TLAPIClient)
#
#
# def update_testlink_result(test_case_id, status, test_plan_name):
#     tlc.reportTCResult(
#         test_case_id=TEST_CASE_ID,  # Passed as keyword argument
#         test_plan_name=TEST_PLAN_NAME,
#         status=status,
#         build_name=BUILD_NAME
#     )
#
#
# def test_successful_login(browser):
#     # Initialize LoginPage
#     login_page = KitaabLoginPage(browser)
#     # Navigate to the login page
#     login_page.enter_username()
#     login_page.click_NextButton()
#     login_page.enter_password()
#     login_page.click_login_button()
#
#     # If login is successful, update TestLink with a pass status
#     update_testlink_result(test_case_id=TEST_CASE_ID, test_plan_name=TEST_PLAN_NAME, status="p")
#
#     # If login fails, update TestLink with a fail status
#     update_testlink_result(test_case_id=TEST_CASE_ID, test_plan_name=TEST_PLAN_NAME, status="f")
import pytest

from pages.desktop.New_bankod_createledger import LedgerList, GroupsList, CostCenterList, Filter
from pages.desktop.New_sundry_creditors_create_ledger import LoginPage, CreateLedgersMainPage


def test_successful_login(browser):
    # Initialize LoginPage
    login_page = LoginPage(browser)
    # Navigate to the login page

    login_page.enter_username()
    login_page.click_NextButton()
    login_page.enter_password()
    login_page.click_login_button()
    Create_ledger_Sundry_creditors_main_page = CreateLedgersMainPage(browser)
    Create_ledger_Sundry_creditors_main_page.click_and_select_organisation_drop_down()


def test_ledger_list(browser):
    Ledger_lists = LedgerList(browser)
    Ledger_lists.ledger_list()


def test_groups_list(browser):
    groups_lists = GroupsList(browser)
    groups_lists.groups_list_elements()


def test_cost_center_list(browser):
    cost_center_lists = CostCenterList(browser)
    cost_center_lists.cost_center_list_elements()


def test_filter(browser):
    filter_button = Filter(browser)
    filter_button.filter()
