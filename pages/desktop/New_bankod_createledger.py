import pyautogui
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import NoSuchElementException, TimeoutException, StaleElementReferenceException, \
    ElementNotInteractableException, ElementClickInterceptedException
import time
from selenium.webdriver import Keys
from selenium.webdriver.common.action_chains import ActionChains
from pynput.keyboard import Key, Controller

import allure


# class KitaabLoginPage:
#     def __init__(self, driver):
#         self.driver = driver
#         self.username_locator = (By.ID, "emailOrPhoneNum")
#         self.nextbutton_locator = (By.XPATH, '//button[@data-testid="sign-in-verify"]')
#         self.password_locator = (By.XPATH, '//input[@id="password"]')
#         self.login_button_locator = (By.XPATH, '//button[normalize-space(text())="Sign in"]')
#
#     def enter_username(self):
#         try:
#             wait = WebDriverWait(self.driver, 50, poll_frequency=3,
#                                  ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
#             enter_username = wait.until(
#                 EC.presence_of_element_located(self.username_locator))
#             enter_username.send_keys("mahesh.k@lotusinsights.in")
#         except (StaleElementReferenceException, TimeoutException, StaleElementReferenceException):
#             pass
#
#     def click_NextButton(self):
#         try:
#             wait = WebDriverWait(self.driver, 50, poll_frequency=3)
#             Click_next_button = wait.until(
#                 EC.element_to_be_clickable(self.nextbutton_locator))
#             self.driver.execute_script("arguments[0].click();", Click_next_button)
#         except (ElementClickInterceptedException, TimeoutException, StaleElementReferenceException):
#             pass
#
#     def enter_password(self):
#         wait = WebDriverWait(self.driver, 50, poll_frequency=3,
#                              ignored_exceptions=[NoSuchElementException, StaleElementReferenceException,
#                                                  TimeoutException])
#         enter_password = wait.until(
#             EC.presence_of_element_located(self.password_locator))
#         enter_password.send_keys("Mahesh@123")
#
#     def click_login_button(self):
#         wait = WebDriverWait(self.driver, 50, poll_frequency=3,
#                              ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
#         Click_login_button = wait.until(
#             EC.element_to_be_clickable(self.login_button_locator))
#         self.driver.execute_script("arguments[0].click();", Click_login_button)


class LedgerList:
    def __init__(self, driver):
        self.driver = driver
        self.click_on_kitaab_image = (
            By.XPATH,
            '//*[@class="c-sidebar-brand-full mobile-logo-width img-fluid inside-logo-full normal-theme-logo"]')
        self.click_on_ledgers = (By.XPATH, '(//*[normalize-space(text())="Ledgers"])[2]')
        self.click_on_number_drop_down = (
            By.XPATH, '(//*[@class="p-dropdown-trigger-icon p-clickable pi pi-chevron-down"])[2]')
        self.click_on_50 = (By.XPATH, '//li[normalize-space(text())="50"]')
        self.ledgers_list = (By.XPATH, '//span[normalize-space(text())="Ledger Name"]//parent::td//p')
        self.take_name_inside_list = (By.XPATH, '(//p[@class="font-size-18 f-600 mb-0 overflow-elipsis"])[2]')
        self.take_inside_inside_text = (By.XPATH, '//p[@class="font-size-14 f-500 text-color-1"]')
        self.click_on_close_button = (By.XPATH, '//*[@class="fi fi-bs-cross font-size-12 text-color-2 v-middle l-h-0"]')
        self.click_on_iterator = (By.XPATH, '//*[@class="p-paginator-icon pi pi-angle-right"]')

    def ledger_list(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_kitaab_image_locator = wait.until(
            EC.presence_of_element_located(self.click_on_kitaab_image))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_kitaab_image_locator).click().perform()
        # click on ledgers-list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_ledgers_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_ledgers))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_ledgers_locator).click().perform()
        time.sleep(2)
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # click_on_number_drop_down_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_on_number_drop_down))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(click_on_number_drop_down_locator).click().perform()
        # time.sleep(2)
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # click_on_50_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_on_50))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(click_on_50_locator).click().perform()
        # time.sleep(2)

        # 1
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[93mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()

        # 2nd page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[94mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"All {text1} = {text2} = {text3} are not equal")
            time.sleep(1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 3rd page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[95mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        #  4th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[96mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        #  5th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[97mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        #  6th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[98mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        #  7th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[99mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 8th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[91mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 9th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[92mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 10th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[93mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 11th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[94mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 12th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[95mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 13th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[96mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 14th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[97mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 15th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[98mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 16th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[99mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 17th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[91mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 18th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[92mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 19th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[93mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 20th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[94mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 21st page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[95mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 22nd page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[96mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 23rd page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[97mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 24th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[98mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()  # 8th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[99mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 25th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[91mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 26th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[92mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 27th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[93mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 28th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[94mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 29th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[95mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 30th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[96mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 31st page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[97mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 32nd page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[98mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 33rd page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[99mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 34th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[91mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 35th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[92mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 36th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[93mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 37th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[94mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 38th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[95mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 39th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[96mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 40th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[97mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 41st page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[98mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 42th page
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_50_locator = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list))
        for i in click_on_50_locator:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_name_inside_list_text = wait.until(
                EC.presence_of_element_located(self.take_name_inside_list))
            text2 = take_name_inside_list_text.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_inside_text_text = wait.until(
                EC.presence_of_element_located(self.take_inside_inside_text))
            text3 = take_inside_inside_text_text.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(f"\033[99mAll texts are:\033[0m All {text1} = {text2} = {text3} are equal")
            else:
                print(f"print {text1} = {text2} = {text3} are not equal")
            time.sleep(1)


class GroupsList:
    def __init__(self, driver):
        self.driver = driver
        self.click_on_kitaab_image = (
            By.XPATH,
            '//*[@class="c-sidebar-brand-full mobile-logo-width img-fluid inside-logo-full normal-theme-logo"]')
        self.click_on_iterator = (By.XPATH, '//*[@class="p-paginator-icon pi pi-angle-right"]')
        self.click_on_groups = (By.XPATH, '(//*[normalize-space(text())="Groups"])[2]')
        self.groups_list = (By.XPATH, '//span[normalize-space(text())="Group Name"]//parent::td//p')
        self.take_heading_list_text = (By.XPATH, '//p[@class="font-size-18 f-500 mb-0 overflow-elipsis"]')
        self.take_inside_text = (By.XPATH, '(//div[@class="col-9 m-b-12 text-color-2 font-size-14 f-600"])[1]')

    def groups_list_elements(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_kitaab_image_locator = wait.until(
            EC.presence_of_element_located(self.click_on_kitaab_image))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_kitaab_image_locator).click().perform()
        # click on ledgers-list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_groups_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_groups))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_groups_locator).click().perform()
        time.sleep(2)
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # click_on_number_drop_down_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_on_number_drop_down))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(click_on_number_drop_down_locator).click().perform()
        # time.sleep(2)
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # click_on_50_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_on_50))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(click_on_50_locator).click().perform()
        # time.sleep(2)

        # 1
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        groups_list_locators = wait.until(
            EC.presence_of_all_elements_located(self.groups_list))
        print("length:", len(groups_list_locators))
        for i in groups_list_locators:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text.split(' - ')[1]
            # print(f"Extracted last part of text: {text2}")
            time.sleep(3)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_locator = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_locator.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[93mAll texts are:\033[0m main page text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 2
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        groups_list_locators = wait.until(
            EC.presence_of_all_elements_located(self.groups_list))
        print("length:", len(groups_list_locators))
        for i in groups_list_locators:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text.split(' - ')[1]
            # print(f"Extracted last part of text: {text2}")
            time.sleep(3)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_locator = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_locator.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[94mAll texts are:\033[0m main page text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 3
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        groups_list_locators = wait.until(
            EC.presence_of_all_elements_located(self.groups_list))
        print("length:", len(groups_list_locators))
        for i in groups_list_locators:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text.split(' - ')[1]
            # print(f"Extracted last part of text: {text2}")
            time.sleep(3)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_locator = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_locator.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[95mAll texts are:\033[0m main page text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 4
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        groups_list_locators = wait.until(
            EC.presence_of_all_elements_located(self.groups_list))
        print("length:", len(groups_list_locators))
        for i in groups_list_locators:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text.split(' - ')[1]
            # print(f"Extracted last part of text: {text2}")
            time.sleep(3)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_locator = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_locator.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[96mAll texts are:\033[0m main page text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 5
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        groups_list_locators = wait.until(
            EC.presence_of_all_elements_located(self.groups_list))
        print("length:", len(groups_list_locators))
        for i in groups_list_locators:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text.split(' - ')[1]
            # print(f"Extracted last part of text: {text2}")
            time.sleep(3)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_locator = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_locator.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[97mAll texts are:\033[0m main page text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 6
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        groups_list_locators = wait.until(
            EC.presence_of_all_elements_located(self.groups_list))
        print("length:", len(groups_list_locators))
        for i in groups_list_locators:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text.split(' - ')[1]
            # print(f"Extracted last part of text: {text2}")
            time.sleep(3)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_locator = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_locator.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[98mAll texts are:\033[0m main page text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 7
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        groups_list_locators = wait.until(
            EC.presence_of_all_elements_located(self.groups_list))
        print("length:", len(groups_list_locators))
        for i in groups_list_locators:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text.split(' - ')[1]
            # print(f"Extracted last part of text: {text2}")
            time.sleep(3)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_locator = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_locator.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[99mAll texts are:\033[0m main page text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(1)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 8
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        groups_list_locators = wait.until(
            EC.presence_of_all_elements_located(self.groups_list))
        print("length:", len(groups_list_locators))
        for i in groups_list_locators:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text.split(' - ')[1]
            # print(f"Extracted last part of text: {text2}")
            time.sleep(3)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_locator = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_locator.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[93mAll texts are:\033[0m main page text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(1)


@allure.story("cost category")
@allure.severity("normal")
class CostCenterList:
    def __init__(self, driver):
        self.driver = driver
        self.click_on_kitaab_image = (
            By.XPATH,
            '//*[@class="c-sidebar-brand-full mobile-logo-width img-fluid inside-logo-full normal-theme-logo"]')
        self.click_on_cost_center_list = (By.XPATH, '(//*[normalize-space(text())="Cost Centers"])[2]')
        self.cost_center_list = (By.XPATH, '//span[normalize-space(text())="Cost Center Name"]//parent::td//p')
        self.take_heading_list_text = (By.XPATH, '(//*[@class="font-size-18 f-600 mb-0 overflow-elipsis"])[2]')
        self.take_inside_text = (By.XPATH, '(//*[@class="font-size-14 f-500 text-color-1"])[1]')
        self.click_on_iterator = (By.XPATH, '//*[@class="p-paginator-icon pi pi-angle-right"]')

    def cost_center_list_elements(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_kitaab_image_locator = wait.until(
            EC.presence_of_element_located(self.click_on_kitaab_image))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_kitaab_image_locator).click().perform()
        # click on ledgers-list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_cost_center_list_lists = wait.until(
            EC.element_to_be_clickable(self.click_on_cost_center_list))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_cost_center_list_lists).click().perform()
        time.sleep(2)
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # click_on_number_drop_down_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_on_number_drop_down))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(click_on_number_drop_down_locator).click().perform()
        # time.sleep(2)
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # click_on_50_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_on_50))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(click_on_50_locator).click().perform()
        # time.sleep(2)

        # 1
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        cost_center_list_lists = wait.until(
            EC.presence_of_all_elements_located(self.cost_center_list))
        print("length:", len(cost_center_list_lists))
        time.sleep(1)
        for i in cost_center_list_lists:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            allure.attach(self.driver.get_screenshot_as_png(), name=text1, attachment_type=allure.attachment_type.PNG)
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_texts = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_texts.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[93mAll texts are:\033[0m main page cost categories list text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 2
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        cost_center_list_lists = wait.until(
            EC.presence_of_all_elements_located(self.cost_center_list))
        print("length:", len(cost_center_list_lists))
        time.sleep(1)
        for i in cost_center_list_lists:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            allure.attach(self.driver.get_screenshot_as_png(), name=text1,
                          attachment_type=allure.attachment_type.PNG)
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_texts = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_texts.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[93mAll texts are:\033[0m main page cost categories list text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 3
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        cost_center_list_lists = wait.until(
            EC.presence_of_all_elements_located(self.cost_center_list))
        print("length:", len(cost_center_list_lists))
        time.sleep(1)
        for i in cost_center_list_lists:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            allure.attach(self.driver.get_screenshot_as_png(), name=text1,
                          attachment_type=allure.attachment_type.PNG)
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_texts = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_texts.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[93mAll texts are:\033[0m main page cost categories list text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 4
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        cost_center_list_lists = wait.until(
            EC.presence_of_all_elements_located(self.cost_center_list))
        print("length:", len(cost_center_list_lists))
        time.sleep(1)
        for i in cost_center_list_lists:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            allure.attach(self.driver.get_screenshot_as_png(), name=text1,
                          attachment_type=allure.attachment_type.PNG)
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_texts = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_texts.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[93mAll texts are:\033[0m main page cost categories list text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 5
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        cost_center_list_lists = wait.until(
            EC.presence_of_all_elements_located(self.cost_center_list))
        print("length:", len(cost_center_list_lists))
        time.sleep(1)
        for i in cost_center_list_lists:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            allure.attach(self.driver.get_screenshot_as_png(), name=text1,
                          attachment_type=allure.attachment_type.PNG)
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_texts = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_texts.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[93mAll texts are:\033[0m main page cost categories list text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 6
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        cost_center_list_lists = wait.until(
            EC.presence_of_all_elements_located(self.cost_center_list))
        print("length:", len(cost_center_list_lists))
        time.sleep(1)
        for i in cost_center_list_lists:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            allure.attach(self.driver.get_screenshot_as_png(), name=text1,
                          attachment_type=allure.attachment_type.PNG)
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_texts = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_texts.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[93mAll texts are:\033[0m main page cost categories list text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 7
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        cost_center_list_lists = wait.until(
            EC.presence_of_all_elements_located(self.cost_center_list))
        print("length:", len(cost_center_list_lists))
        time.sleep(1)
        for i in cost_center_list_lists:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            allure.attach(self.driver.get_screenshot_as_png(), name=text1,
                          attachment_type=allure.attachment_type.PNG)
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_texts = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_texts.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[93mAll texts are:\033[0m main page cost categories list text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 8
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        cost_center_list_lists = wait.until(
            EC.presence_of_all_elements_located(self.cost_center_list))
        print("length:", len(cost_center_list_lists))
        time.sleep(1)
        for i in cost_center_list_lists:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            allure.attach(self.driver.get_screenshot_as_png(), name=text1,
                          attachment_type=allure.attachment_type.PNG)
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_texts = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_texts.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[93mAll texts are:\033[0m main page cost categories list text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 9
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        cost_center_list_lists = wait.until(
            EC.presence_of_all_elements_located(self.cost_center_list))
        print("length:", len(cost_center_list_lists))
        time.sleep(1)
        for i in cost_center_list_lists:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            allure.attach(self.driver.get_screenshot_as_png(), name=text1,
                          attachment_type=allure.attachment_type.PNG)
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_texts = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_texts.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[93mAll texts are:\033[0m main page cost categories list text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 10
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        cost_center_list_lists = wait.until(
            EC.presence_of_all_elements_located(self.cost_center_list))
        print("length:", len(cost_center_list_lists))
        time.sleep(1)
        for i in cost_center_list_lists:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            allure.attach(self.driver.get_screenshot_as_png(), name=text1,
                          attachment_type=allure.attachment_type.PNG)
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_texts = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_texts.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[93mAll texts are:\033[0m main page cost categories list text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 11
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        cost_center_list_lists = wait.until(
            EC.presence_of_all_elements_located(self.cost_center_list))
        print("length:", len(cost_center_list_lists))
        time.sleep(1)
        for i in cost_center_list_lists:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            allure.attach(self.driver.get_screenshot_as_png(), name=text1,
                          attachment_type=allure.attachment_type.PNG)
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_texts = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_texts.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[93mAll texts are:\033[0m main page cost categories list text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(2)

        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_iterator_element = wait.until(
            EC.element_to_be_clickable(self.click_on_iterator))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_iterator_element).click().perform()
        time.sleep(3)

        # 12
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        cost_center_list_lists = wait.until(
            EC.presence_of_all_elements_located(self.cost_center_list))
        print("length:", len(cost_center_list_lists))
        time.sleep(1)
        for i in cost_center_list_lists:
            text1 = i.text
            actions = ActionChains(self.driver)
            actions.move_to_element(i).click().perform()
            time.sleep(4)
            allure.attach(self.driver.get_screenshot_as_png(), name=text1,
                          attachment_type=allure.attachment_type.PNG)
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_heading_list_text_locator = wait.until(
                EC.presence_of_element_located(self.take_heading_list_text))
            text2 = take_heading_list_text_locator.text
            time.sleep(2)
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            take_inside_text_texts = wait.until(
                EC.presence_of_element_located(self.take_inside_text))
            text3 = take_inside_text_texts.text
            time.sleep(2)
            if text1 == text2 == text3:
                print(
                    f"\033[93mAll texts are:\033[0m main page cost categories list text - {[text1]}  = sub page heading text - {[text2]}   = inner text - {[text3]} are equal")
            else:
                print(f"All {text1} ={text2} = {text3} are not equal")
            time.sleep(2)


class Filter:
    def __init__(self, driver):
        self.driver = driver
        self.click_on_kitaab_image = (
            By.XPATH,
            '//*[@class="c-sidebar-brand-full mobile-logo-width img-fluid inside-logo-full normal-theme-logo"]')
        self.click_on_ledgers = (By.XPATH, '(//*[normalize-space(text())="Ledgers"])[2]')
        self.click_on_filters = (By.XPATH, '(//*[@class="p-column-filter-menu-button p-link"])[1]')
        self.active_filter = (
            By.XPATH, '//button[@class="p-column-filter-menu-button p-link p-column-filter-menu-button-active"]')
        self.mouse_hover_to_ledger_name_to_display_filter = (
            By.XPATH, '(//span[normalize-space(text())="Ledger Name"])[1]')
        self.click_on_filter_drop_down = (
            By.XPATH, '(//span[@class="p-dropdown-trigger-icon p-clickable pi pi-chevron-down"])[3]')
        self.filter_list = (By.XPATH, '//*[normalize-space(text())="Not contains"]//ancestor::ul//li')
        self.search_bar = (By.XPATH, '//input[@class="p-inputtext p-component p-column-filter"]')
        self.click_on_apply_button = (By.XPATH, '//span[normalize-space(text())="Apply"]')
        self.ledgers_list = (By.XPATH, '//span[normalize-space(text())="Ledger Name"]//parent::td//p')
        self.click_on_iterator = (By.XPATH, '//*[@class="p-paginator-icon pi pi-angle-right"]')
        self.click_on_starts_with = (By.XPATH, '//*[@aria-label="Starts with"]')
        self.click_on_contains = (By.XPATH, '//*[@aria-label="Contains"]')
        self.click_on_number_drop_down = (
            By.XPATH, '(//*[@class="p-dropdown-trigger-icon p-clickable pi pi-chevron-down"])[2]')
        self.click_on_50 = (By.XPATH, '//li[normalize-space(text())="50"]')
        self.click_on_20 = (By.XPATH, '//li[normalize-space(text())="10"]')
        self.click_on_iterator = (By.XPATH, '//*[@class="p-paginator-icon pi pi-angle-right"]')

    def filter(self):
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_kitaab_image_locator = wait.until(
            EC.presence_of_element_located(self.click_on_kitaab_image))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_kitaab_image_locator).click().perform()
        # click on ledgers-list
        wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        click_on_ledgers_locator = wait.until(
            EC.element_to_be_clickable(self.click_on_ledgers))
        actions = ActionChains(self.driver)
        actions.move_to_element(click_on_ledgers_locator).click().perform()
        time.sleep(2)

        # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # click_on_number_drop_down_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_on_number_drop_down))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(click_on_number_drop_down_locator).click().perform()
        # time.sleep(2)
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # click_on_20_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_on_20))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(click_on_20_locator).click().perform()
        # time.sleep(2)
        # sample
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # mouse_hover_to_ledger_name_to_display_filter_locator = wait.until(
        #     EC.element_to_be_clickable(self.mouse_hover_to_ledger_name_to_display_filter))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(mouse_hover_to_ledger_name_to_display_filter_locator).perform()
        #
        # # click on ledger name filter
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # click_on_filters_locator = wait.until(
        #     EC.visibility_of_element_located(self.click_on_filters))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(click_on_filters_locator).click().perform()
        # time.sleep(2)
        #
        # # filter loop
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # dropdown = wait.until(
        #     EC.element_to_be_clickable(self.click_on_filter_drop_down))
        # actions.move_to_element(dropdown).click().perform()
        # time.sleep(2)
        #
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # click_on_starts_with_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_on_starts_with))
        # actions.move_to_element(click_on_starts_with_locator).click().perform()
        # time.sleep(2)
        #
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # search_bar_element = wait.until(
        #     EC.presence_of_element_located(self.search_bar))
        # search_bar_element.send_keys("s")
        # time.sleep(2)
        # click_on_apply_button_locator = wait.until(
        #     EC.presence_of_element_located(self.click_on_apply_button))
        # actions.move_to_element(click_on_apply_button_locator).click().perform()
        # time.sleep(4)
        # ledgers_list_locator = wait.until(
        #     EC.presence_of_all_elements_located(self.ledgers_list))
        # length = len(ledgers_list_locator)
        #
        # for j in range(length):
        #     element = ledgers_list_locator[j]
        #     text = element.text
        #     if 's' in text.lower():
        #         print(f"the {text} contains s")
        #     else:
        #         print(f"the {text} not contains s")
        #
        # click_on_iterator_locator = wait.until(
        #     EC.presence_of_element_located(self.click_on_iterator))
        # actions.move_to_element(click_on_iterator_locator).click().perform()
        #
        # ledgers_list_locator = wait.until(
        #     EC.presence_of_all_elements_located(self.ledgers_list))
        # length = len(ledgers_list_locator)
        #
        # for j in range(length):
        #     element = ledgers_list_locator[j]
        #     text = element.text
        #     if 's' in text.lower():
        #         print(f"the {text} contains s")
        #     else:
        #         print(f"the {text} not contains s")
        #
        # time.sleep(3)
        # # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # # mouse_hover_to_ledger_name_to_display_filter_locator = wait.until(
        # #     EC.element_to_be_clickable(self.mouse_hover_to_ledger_name_to_display_filter))
        # # actions = ActionChains(self.driver)
        # # actions.move_to_element(mouse_hover_to_ledger_name_to_display_filter_locator).perform()
        # # time.sleep(3)
        #
        # # click on ledger name filter
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # active_filter_locator = wait.until(
        #     EC.presence_of_element_located(self.active_filter))
        # actions = ActionChains(self.driver)
        # actions.move_to_element(active_filter_locator).click().perform()
        # time.sleep(2)
        #
        # # filter loop
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # dropdown = wait.until(
        #     EC.element_to_be_clickable(self.click_on_filter_drop_down))
        # actions.move_to_element(dropdown).click().perform()
        # time.sleep(2)
        #
        # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # click_on_contains_locator = wait.until(
        #     EC.element_to_be_clickable(self.click_on_contains))
        # actions.move_to_element(click_on_contains_locator).click().perform()
        # time.sleep(2)
        #
        # # wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        # # search_bar_element = wait.until(
        # #     EC.presence_of_element_located(self.search_bar))
        # # search_bar_element.send_keys("d")
        # # # actions.move_to_element(search_bar_element).send_keys("d").perform()
        #
        # click_on_apply_button_locator = wait.until(
        #     EC.presence_of_element_located(self.click_on_apply_button))
        # actions.move_to_element(click_on_apply_button_locator).click().perform()
        # time.sleep(3)
        #
        # for j in range(length):
        #     element = ledgers_list_locator[j]
        #     text = element.text
        #     if 's' in text.lower():
        #         print(f"the {text} contains s")
        #     else:
        #         print(f"the {text} not contains s")
        #
        # actions.move_to_element(click_on_iterator_locator).click().perform()
        # count = 0
        # for i in range(20):
        #     print(f"\033[93mOuter loop iteration {i + 1}\033[0m")
        #     wait = WebDriverWait(self.driver, 50, poll_frequency=3)
        #     click_on_iterator_element = wait.until(
        #         EC.element_to_be_clickable(self.click_on_iterator))
        #     actions = ActionChains(self.driver)
        #     actions.move_to_element(click_on_iterator_element).click().perform()
        #     time.sleep(3)
        #     for j in range(length):
        #         ledgers_list_locator = wait.until(
        #             EC.presence_of_all_elements_located(self.ledgers_list))
        #         element = ledgers_list_locator[j]
        #         text = element.text
        #         count += 1
        #         if 's' in text.lower():
        #             print(f"Iteration {count}: The text '{text}' contains 's'.")
        #         else:
        #             print(f"Iteration {count}: The text '{text}' does not contain 's'.")
        #         time.sleep(2)
        #     time.sleep(2)
        #

        for k in range(3):
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            mouse_hover_to_ledger_name_to_display_filter_locator = wait.until(
                EC.element_to_be_clickable(self.mouse_hover_to_ledger_name_to_display_filter))
            actions = ActionChains(self.driver)
            actions.move_to_element(mouse_hover_to_ledger_name_to_display_filter_locator).perform()

            # click on ledger name filter
            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            click_on_filters_locator = wait.until(
                EC.visibility_of_element_located(self.click_on_filters))
            actions = ActionChains(self.driver)
            actions.move_to_element(click_on_filters_locator).click().perform()
            time.sleep(2)

            wait = WebDriverWait(self.driver, 50, poll_frequency=3)
            dropdown = wait.until(
                EC.element_to_be_clickable(self.click_on_filter_drop_down))
            actions.move_to_element(dropdown).click().perform()
            time.sleep(2)

            filter_list_locator = wait.until(
                EC.presence_of_all_elements_located(self.filter_list))
            for m in filter_list_locator:
                filter_list_locator = wait.until(
                    EC.presence_of_all_elements_located(self.filter_list))
                actions = ActionChains(self.driver)
                actions.move_to_element(m).click().perform()
                time.sleep(2)
                wait = WebDriverWait(self.driver, 50, poll_frequency=3)
                search_bar_element = wait.until(
                    EC.presence_of_element_located(self.search_bar))
                search_bar_element.send_keys("s")
                time.sleep(2)
                click_on_apply_button_locator = wait.until(
                    EC.presence_of_element_located(self.click_on_apply_button))
                actions.move_to_element(click_on_apply_button_locator).click().perform()
                time.sleep(4)

                ledgers_list_locator = wait.until(
                    EC.presence_of_all_elements_located(self.ledgers_list))
                length = len(ledgers_list_locator)

                for j in range(length):
                    element = ledgers_list_locator[j]
                    text = element.text
                    if 's' in text.lower():
                        print(f"the {text} contains s")
                    else:
                        print(f"the {text} not contains s")
                count = 0
                # for i in range(20):
                for i in enumerate(ledgers_list_locator):
                    wait = WebDriverWait(self.driver, 50, poll_frequency=3)
                    click_on_iterator_element = wait.until(
                        EC.element_to_be_clickable(self.click_on_iterator))
                    actions = ActionChains(self.driver)
                    actions.move_to_element(click_on_iterator_element).click().perform()
                    time.sleep(3)
                    # for j in range(length):
                    for j in enumerate(ledgers_list_locator):
                        ledgers_list_locator = wait.until(
                            EC.presence_of_all_elements_located(self.ledgers_list))
                        element = ledgers_list_locator[j]
                        text = element.text
                        count += 1
                        if 's' in text.lower():
                            print(f"Iteration {count}: The text '{text}' contains 's'.")
                        else:
                            print(f"Iteration {count}: The text '{text}' does not contain 's'.")
                        time.sleep(2)
                    time.sleep(2)

