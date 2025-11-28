from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common import NoSuchElementException, TimeoutException, StaleElementReferenceException, \
    ElementClickInterceptedException
from selenium.webdriver.support import expected_conditions as EC
import time


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_locator = (By.ID, "emailOrPhoneNum")
        self.nextbutton_locator = (By.XPATH, "//button[@data-testid= 'sign-in-verify']")
        self.password_locator = (By.XPATH, "//input[@data-testid='password-input']")
        self.login_button_locator = (By.XPATH, "//button[@type='submit']")

    def enter_username(self, username):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_CreateButton_On_MainPage = wait.until(
            EC.presence_of_element_located(self.username_locator))
        Click_CreateButton_On_MainPage.send_keys(username)

    def click_NextButton(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_CreateButton_On_MainPage = wait.until(
            EC.presence_of_element_located(self.nextbutton_locator))
        Click_CreateButton_On_MainPage.click()

    def enter_password(self, password):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException,
                                                 TimeoutException])
        Click_CreateButton_On_MainPage = wait.until(
            EC.presence_of_element_located(self.password_locator))
        Click_CreateButton_On_MainPage.send_keys(password)

    def click_login_button(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3,
                             ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        Click_CreateButton_On_MainPage = wait.until(
            EC.presence_of_element_located(self.login_button_locator))
        Click_CreateButton_On_MainPage.click()


class Tds_rate_mapping:
    def __init__(self, driver):
        self.driver = driver
        self.sign_in_page_Toast_message = (
            By.XPATH, '//div[normalize-space(text())="Welcome back! You have successfully signed in."]')
        self.click_on_main_drop_down_locator = (
            By.XPATH, '(//span[@class="p-dropdown-trigger-icon p-clickable pi pi-chevron-down"])[1]')
        self.select_organisation_in_drop_down_locator = (By.XPATH,
                                                         '(//div[@class="overflow-elipsis font-size-14 legal-name" and text()="Lotus Wireless Technologies India Pvt. Ltd -T1st1"])[1]')
        self.click_on_create_button_locator = (By.XPATH, '//a[@class="btn btn-primary dropdown-toggle h-36px"]')
        self.click_on_new_button_locator = (
            By.XPATH, '//button[normalize-space(text())="New"]')
        self.click_on_statutory_locator = (By.XPATH,
                                           '//button[@class="btn btn-link btn-lg font-size-14 text-dark text-start border-radius-5px" and @id="MODULE4"]')
        self.click_on_tds_button_locator = (By.XPATH,
                                            '//button[@class="btn btn-link btn-sm font-size-14 text-dark text-start text-color-3" and @id="SUB_MODULE5"]')
        self.search_box_locator = (By.XPATH,
                                   '//input[@class="p-inputtext p-component form-control h-40px shadow-none filter-search-inp figma-bg"]')
        self.tds_nature_of_payment_sorting = (
            By.XPATH, '(//span[@class="p-sortable-column-icon pi pi-fw pi-sort-alt"])[1]')
        self.search_box_list_locator = (By.XPATH, '//tbody[@class="p-datatable-tbody"]//tr')
        self.list_in_tds_compare_with_tds_nature_of_payment = (By.XPATH, '//tbody[@class="p-datatable-tbody"]//tr//td')
        self.click_on_kitaab_image_locator = (By.XPATH, '//div[@class="pe-3-1rem header-beside-logo"]')
        self.click_tds_nature_of_payment_locator = (By.XPATH, '//div[normalize-space(text())="TDS Nature of Payment"]')
        self.tds_nature_of_payment_list = (By.XPATH, '//tbody[@class="p-datatable-tbody"]//tr//td')
        self.default_tds_list_dropdown = (By.XPATH, '(//i[@class="fi fi-ss-angle-small-down font-size-18"])[1]')
        self.list_of_tds_nature_of_payment = (
            By.XPATH, '//ul[@class="MuiAutocomplete-listbox autocomplete-listbox css-ue1yok"]//li')
        self.click_on_ledgers_button = (By.XPATH, '(//i[@class="fi fi-br-book-bookmark text-primary font-size-14"])[1]')
        self.search_box_in_ledger_list = (By.XPATH,
                                          '//input[@class="p-inputtext p-component form-control h-40px shadow-none filter-search-inp figma-bg"]')
        self.ledgers_list_based_on_group = (
            By.XPATH, '//tbody[@class="p-datatable-tbody"]/tr/td/span[normalize-space(text())="Ledger Name"]')

    def print_toast_message_after_sign_in(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        Toast_message = wait.until(
            EC.presence_of_element_located(self.sign_in_page_Toast_message))
        if Toast_message.is_displayed():
            Toast_message1 = Toast_message.text
            if Toast_message1 == "Welcome back! You have successfully signed in.":
                print("Toast message successfully signed in")
            else:
                print("Toast message is not successfully captured")
        else:
            print("Toast message is not displayed")

    def click_on_main_drop_down(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        click_on_main_drop_down_element = wait.until(
            EC.presence_of_element_located(self.click_on_main_drop_down_locator))
        click_on_main_drop_down_element.click()

    def select_organisation_in_drop_down(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        select_organisation_in_new_drop_down_element = wait.until(
            EC.presence_of_element_located(self.select_organisation_in_drop_down_locator))
        select_organisation_in_new_drop_down_element.click()

    def click_on_create_button(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        click_on_create_button_element = wait.until(
            EC.presence_of_element_located(self.click_on_create_button_locator))
        click_on_create_button_element.click()

        time.sleep(5)

    def click_on_new_button(self):
        wait = WebDriverWait(self.driver, 30, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_new_button_element = wait.until(
            EC.presence_of_element_located(self.click_on_new_button_locator))
        click_on_new_button_element.click()

    def click_on_statutory(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        click_on_statutory_element = wait.until(
            EC.presence_of_element_located(self.click_on_statutory_locator))
        click_on_statutory_element.click()

    def click_on_tds_button(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        click_on_tds_button_element = wait.until(
            EC.presence_of_element_located(self.click_on_tds_button_locator))
        click_on_tds_button_element.click()

        time.sleep(10)

    def search_box(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        Enter_text_in_search_box = wait.until(
            EC.presence_of_element_located(self.search_box_locator))
        Enter_text_in_search_box.send_keys("Commission Or Brokerage")

        # list
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        list_locator = wait.until(
            EC.presence_of_all_elements_located(self.search_box_list_locator))
        print("the length of list in list locator:", len(list_locator))
        for element in list_locator:
            if element == Enter_text_in_search_box.get_attribute("value"):
                print(f'{element}')
                break
        time.sleep(5)
        Enter_text_in_search_box.send_keys(Keys.CONTROL + "a")
        time.sleep(3)
        Enter_text_in_search_box.send_keys(Keys.DELETE)
        time.sleep(7)
        print("after releasing:", len(list_locator))
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        list_locator = wait.until(
            EC.presence_of_all_elements_located(self.search_box_list_locator))
        text_list_before = []
        for element in list_locator:
            # Introduce a 3-second delay before processing each element
            time.sleep(3)
            # Extract text content from the current element and append to the list
            element_text = element.text
            text_list_before.append(element_text)
        # list_of_tds_nature_of_payment_before1 = [element.text for element in list_locator if time.sleep(3) is None]
        print("The length before sorting button:", len(text_list_before))
        time.sleep(5)
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        tds_nature_of_payment_sorting = wait.until(
            EC.presence_of_element_located(self.tds_nature_of_payment_sorting))
        tds_nature_of_payment_sorting.click()
        time.sleep(5)
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        list_locator = wait.until(
            EC.presence_of_all_elements_located(self.search_box_list_locator))
        text_list_after = []
        for element in list_locator:
            # Introduce a 3-second delay before processing each element
            time.sleep(3)
            # Extract text content from the current element and append to the list
            element_text = element.text
            text_list_after.append(element_text)
        # list_elements_after = [element.text for element in list_locator if time.sleep(3) is None]
        print("The length after sorting button:", len(text_list_after))
        is_reversed = text_list_before == text_list_after[::-1]

        if is_reversed:
            print("List is reversed!")
        else:
            print("List is not reversed!")
        # except (StaleElementReferenceException, TimeoutException):
        #     pass

    time.sleep(8)

    def check_dropdown_to_get_list_from_ledgers_list(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])

        default_tds_list_element_drop_down = wait.until(
            EC.presence_of_element_located(self.default_tds_list_dropdown))
        default_tds_list_element_drop_down.click()

        get_lst_of_default_tds_ledger = wait.until(
            EC.presence_of_element_located(self.list_of_tds_nature_of_payment))

        # click on kitaab
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_kitaab_image = wait.until(
            EC.presence_of_element_located(self.click_on_kitaab_image_locator))
        click_on_kitaab_image.click()
        time.sleep(5)
        # click on ledgers
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_ledgers_element = wait.until(
            EC.presence_of_element_located(self.click_on_ledgers_button))
        click_on_ledgers_element.click()
        time.sleep(7)
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        search_box_in_ledgers_list_element = wait.until(
            EC.presence_of_element_located(self.search_box_in_ledger_list))
        # search_elements = ["Duties & Taxes", "Current Liabilities"]
        # for element in search_elements:
        #     search_box_in_ledgers_list_element.send_keys("element")
        #     wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        #     search_box_in_ledgers_list_element = wait.until(
        #         EC.presence_of_all_elements_located(self.ledgers_list_based_on_group))
        #
        #     first_list = [element.text for element in search_box_in_ledgers_list_element]
        #     # print(first_list)
        #     # second_list = [element.text for element in search_box_in_ledgers_list_element]
        #     # print(second_list)
        #     actual_list = first_list.append(second_list)
        #     print(actual_list)
        #
        #     if get_lst_of_default_tds_ledger.text == actual_list:
        #         print("both lists are same")
        #     else:
        #         print("both lists are not same")
        time.sleep(5)
        search_box_in_ledgers_list_element.send_keys("Duties & Taxes")
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        search_box_in_ledgers_list_element = wait.until(
            EC.presence_of_all_elements_located(self.ledgers_list_based_on_group))

        first_list = [element.text for element in search_box_in_ledgers_list_element]
        search_box_in_ledgers_list_element.send_keys(Keys.CONTROL + "a")
        search_box_in_ledgers_list_element.send_keys(Keys.DELETE)
        search_box_in_ledgers_list_element.send_keys("Current Liabilities")
        second_list = [element.text for element in search_box_in_ledgers_list_element]

        combine_list = first_list.append(second_list)
        if combine_list.text == get_lst_of_default_tds_ledger.text:

            print("both lists are same")
        else:
            print("both lists are not same")

    def tds_list_with_nature_of_payment(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        tds_list_with_nature_of_payment_element_in_tds = wait.until(
            EC.presence_of_all_elements_located(self.list_in_tds_compare_with_tds_nature_of_payment))
        print("the length of list in tds list-duplicate:", len(tds_list_with_nature_of_payment_element_in_tds))

        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_kitaab_image = wait.until(
            EC.presence_of_element_located(self.click_on_kitaab_image_locator))
        click_on_kitaab_image.click()

        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        click_on_tds_nature_of_payment_button = wait.until(
            EC.presence_of_element_located(self.click_tds_nature_of_payment_locator))
        click_on_tds_nature_of_payment_button.click()

        time.sleep(7)

        wait = WebDriverWait(self.driver, 10, poll_frequency=3, ignored_exceptions=[Exception])
        tds_nature_of_payment_actual = wait.until(
            EC.presence_of_all_elements_located(self.tds_nature_of_payment_list))
        print("the length of list in tds list-actual:", len(tds_nature_of_payment_actual))

        if len(tds_nature_of_payment_actual) == len(tds_list_with_nature_of_payment_element_in_tds):
            print(
                "The lengths of both tds_nature_of_payment_actual and tds_list_with_nature_of_payment_element_in_tds are equal")
        else:
            for element1, element2 in zip(tds_list_with_nature_of_payment_element_in_tds, tds_nature_of_payment_actual):
                if element1.text == element2.text:
                    time.sleep(5)
                    print(
                        "both the text elements of tds_list_with_nature_of_payment_element_in_tds and tds_nature_of_payment_actual are same")
                else:
                    print(
                        "both the text elements of tds_list_with_nature_of_payment_element_in_tds and tds_nature_of_payment_actual are not same")
