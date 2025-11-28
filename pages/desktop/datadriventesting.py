# import time
# import sys
# from selenium.common import ElementNotVisibleException, NoSuchElementException, TimeoutException, \
#     StaleElementReferenceException
# from selenium.webdriver import Keys
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.wait import WebDriverWait
#
# from selenium.webdriver.support import expected_conditions as EC
# from pages.desktop import XLUtils
#
# from tests.conftest import *
# from selenium.webdriver.common.action_chains import ActionChains
#
#
# class LoginPage:
#     def __init__(self, driver):
#         self.driver = driver
#         self.username_locator = (By.ID, "emailOrPhoneNum")
#         self.nextbutton_locator = (By.XPATH, "//button[@data-testid= 'sign-in-verify']")
#         self.password_locator = (By.XPATH, "//input[@data-testid='password-input']")
#         self.login_button_locator = (By.XPATH, "//button[@type='submit']")
#         self.sign_in_text = (By.XPATH, '//a[normalize-space(text())="Forgot Password?"]')
#
#     def sign_in_text_displayed(self):
#         wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
#         sign_in_text_locator = wait.until(
#             EC.presence_of_element_located(self.sign_in_text))
#         return sign_in_text_locator
#
#     def enter_username(self, username):
#         self.driver.find_element(*self.username_locator).send_keys(username)
#
#     def click_NextButton(self):
#         self.driver.find_element(*self.nextbutton_locator).click()
#
#     def enter_password(self, password):
#         self.driver.find_element(*self.password_locator).send_keys(password)
#
#     def click_login_button(self):
#         self.driver.find_element(*self.login_button_locator).click()


# write xslx
import openpyxl
from openpyxl import Workbook, load_workbook

# wb = Workbook()
# ws = wb.active
#
# # writing in single line
# # ws['A2'] = "Dinesh is a skilled boy"
# # writing multiple lines of data
# test_data = [["Dinesh","ganesh","mahesh"],["anna","brother","sister"]]
# for data in test_data:
#     ws.append(data)
# wb.save("C:\\Users\\Dinesh\\Documents\\datadriventestinglogin.xlsx")


wb = load_workbook("C:\\Users\\Dinesh\\Documents\\datadriventestinglogin.xlsx")
sh = wb['dinesh2']
row_count = sh.max_row
print(f"maximum row count:", row_count)
col_count = sh.max_column
print(f"maximum column count:", col_count)

for i in range(1, row_count + 1):
    for j in range(1, col_count + 1):
        print(f"the text:", sh.cell(row=i, column=j).value)
    print('\n')
