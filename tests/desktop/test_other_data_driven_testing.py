import time

from pages.desktop.datadriventesting1 import LoginPageDataDrivenTesting
from ddt import ddt, file_data, data, unpack
import json
import pytest

with open("./testdata/datadrivendata.json") as f:
    testdata = json.load(f)

# Convert JSON data to a list of tuples
testdata_tuples = [(data['username'], data['password']) for entry in testdata[0]['user_name_locator'] for data in entry.values()]
@pytest.mark.parametrize("username,password", testdata_tuples)
def test_successful_login(browser, username, password):
    # Initialize LoginPage
    login_page = LoginPageDataDrivenTesting(browser)
    login_page.enter_username(username)
    login_page.click_NextButton()
    login_page.enter_password(password)
    login_page.click_login_button()
    login_page.log_out_click()
    login_page.click_logout()

testdata_tuples = [(data['username'], data['password']) for data in testdata[1]['user_name_locator1'][0].values()]
@pytest.mark.parametrize("username,password", testdata_tuples)
def test_successful_login1(browser, username, password):
    login_page = LoginPageDataDrivenTesting(browser)
    login_page.enter_username(username)
    login_page.click_NextButton()
    login_page.enter_password(password)
    login_page.click_login_button()


def test_ledger_name(browser):
    login_page = LoginPageDataDrivenTesting(browser)
    login_page.ledger_name()

testdata_tuples = [item['ledgername'] for ledger_dict in testdata[2]['ledger_name'] for item in ledger_dict.values()]
@pytest.mark.parametrize("ledgername", testdata_tuples)
def test_ledger_name2(browser, ledgername):
    login_page = LoginPageDataDrivenTesting(browser)
    login_page.ledger_name_input_feild()
    login_page.ledger_name_input_feild1(ledgername)
    time.sleep(2)


testdata_tuples = [(data['ledgernamewith100'] * 20) for data in testdata[3]['ledger_name_with_100'][0].values()]
@pytest.mark.parametrize("ledgernamewith100", testdata_tuples)
def test_ledger_name_with_100(browser,ledgernamewith100):
    login_page = LoginPageDataDrivenTesting(browser)
    login_page.ledger_name_input_feild_for_100_characters(ledgernamewith100)
    login_page.select_sundry_creditors()


testdata_tuples = [item['frd_list'] for item in testdata[4]['registration_type_drop_down']]
@pytest.mark.parametrize("frd_list", testdata_tuples)
def test_registration_type(browser,frd_list):
    login_page = LoginPageDataDrivenTesting(browser)
    login_page.registration_type(frd_list)

