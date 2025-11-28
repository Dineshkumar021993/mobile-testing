import pytest
from selenium import webdriver
from appium import webdriver as appium_webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import base64
from datetime import datetime
import pytest_html
import os


@pytest.fixture(scope="module")
def browser():
    options = Options()
    # options.debugger_address = "localhost:9001"
    options.binary_location = "D:\\kitaab-desktop-app-and-mobile-testing\\drivers\\desktop\\Kitaab 0.1.7.exe"
    service_object = Service(executable_path="D:\\kitaab-desktop-app-and-mobile-testing\\drivers\\desktop"
                             "\\chromedriver.exe")
    driver = webdriver.Chrome(options=options, service=service_object)
    yield driver  # Provide the driver object to all test cases
    driver.quit()  # Teardown: Close the driver at the end of the session


@pytest.fixture(scope="function")
def appium_driver(request, pytestconfig):
    # Desired capabilities for your mobile app
    desired_caps = {
        "platformName": "Android",  # Change to "iOS" if testing on iOS
        "platformVersion": "12.0",  # Change to the desired version
        "deviceName": "kitaabDesktopandMobile",  # Change to your device name
        # Replace with the path to your APK
        # "app": "D:\\kitaab-desktop-app-and-mobile-testing\\drivers\\desktop\\app.apk",
        "app": "D:\\kitaab-desktop-app-and-mobile-testing\\drivers\\Application\\app.apk",
        "automationName": "UiAutomator2",
        "appPackage": "in.lotusinsights.kitaab",
        # "appActivity": "in.lotusinsights.kitaab.MainActivity"
        "appActivity": "in.lotusinsights.kitaab.NexusLauncherActivity"
        # Add more desired capabilities as needed
    }

    # Appium server URL
    # Replace with your Appium server URL
    appium_server_url = "http://localhost:4723"

    # Get the test case name
    test_case_name = request.node.name

    # Initialize the Appium driver
    driver = appium_webdriver.Remote(appium_server_url, desired_caps)

    # Function to capture a screenshot
    def capture_screenshot(name):
        driver.save_screenshot(name)

    # Capture a screenshot before test execution with a unique name
    before_screenshot_name = f"before_{test_case_name}.png"
    capture_screenshot(before_screenshot_name)

    yield driver  # Provide the driver object to all test cases

    # Capture a screenshot after test execution with a unique name
    after_screenshot_name = f"after_{test_case_name}.png"
    capture_screenshot(after_screenshot_name)

    request.node.screenshot_before = before_screenshot_name
    request.node.screenshot_after = after_screenshot_name

    # Teardown: Quit the driver at the end of the session
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extras = getattr(report, "extras", [])
    print(report)
    if report.when == "call":
        print(item)
        appium_driver = item.funcargs.get("appium_driver", None)
        file_name = "sample.png"
        appium_driver.save_screenshot(file_name)
        before_screenshot = getattr(item, "screenshot_before", None)
        after_screenshot = getattr(item, "screenshot_after", None)

        print("before_screenshot", before_screenshot)
        print("after_screenshot", after_screenshot)

        # List down the attributes of the 'item' object
        attributes = dir(item)

        # Print the list of attributes
        # for attribute in attributes:
        #     print(attribute)
        print("report_info", item.reportinfo)
        print("request", item._request)

        attributes = dir(item._request.node)
        for attribute in attributes:
            print(attribute)

        # always add url to report
        extras.append(pytest_html.extras.url("https://kitaabdev.finsights.biz/"))
        # Add both before and after screenshots
        if before_screenshot and after_screenshot:
            for screenshot in [before_screenshot, after_screenshot]:
                html = (
                    f'<div><img src="{screenshot}" alt="screenshot" '
                    'style="width:304px;height:228px;" '
                    'onclick="window.open(this.src)" align="right"/></div>'
                )
                extras.append(pytest_html.extras.html(html))
        xfail = hasattr(report, "wasxfail")
        if (report.skipped and xfail) or (report.failed and not xfail):
            # only add additional html on failure
            extras.append(pytest_html.extras.html("<div>Additional HTML</div>"))
        report.extras = extras
