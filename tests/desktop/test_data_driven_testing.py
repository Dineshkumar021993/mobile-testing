# import time
# import pytest
#

from pages.desktop import XLUtils
#
# path = "C:\\Users\\Dinesh\\Documents\\datadriventestinglogin.xlsx"
#
#
# def test_row_count(browser):
#     rows = XLUtils.getRowCount(path, 'sheet1')
#     length = len(rows)
#     print(length)
#
#     for r in range(2, length + 1):
#         username = XLUtils.readData(path, "sheet1", r, 1)
#         password = XLUtils.readData(path, "sheet1", r, 2)
#
#         # @pytest.mark.parametrize("username, password")
#         # def test_successful_login(browser, username, password):
#         login_page = LoginPage(browser)
#         login_page.enter_username(username)
#         time.sleep(2)
#         login_page.click_NextButton()
#         time.sleep(2)
#         login_page.enter_password(password)
#         time.sleep(2)
#         login_page.click_login_button()
#         time.sleep(5)
#
#         sign_in_text_locator = login_page.sign_in_text_displayed()
#
#         if sign_in_text_locator:
#             print("Test Passed")
#             XLUtils.writeData(path, "sheet1", r, 3, "Test Passed")
#         else:
#             print("Test Failed")
#             XLUtils.writeData(path, "sheet1", r, 3, "Test Failed")

import time
import pytest
from pages.desktop import XLUtils
from pages.desktop.XLUtils import getRowCount, getColumnCount, readData, writeData
from selenium.webdriver.common.by import By

path = "C:\\Users\\Dinesh\\Documents\\datadriventestinglogin.xlsx"

username_locator = (By.ID, "emailOrPhoneNum")

rows = XLUtils.getRowCount(path, 'sheet1')
for r in range(2, rows + 1):  # assuming row count includes header
    username = XLUtils.readData(path, "sheet1", r, 1)
    password = XLUtils.readData(path, "sheet1", r, 2)







