import pytest
from appium import webdriver


@pytest.fixture(scope="module")
def appium_driver():
    # Desired capabilities for your mobile app
    desired_caps = {
        "platformName": "Android",  # Change to "iOS" if testing on iOS
        "platformVersion": "12.0",  # Change to the desired version
        "deviceName": "kitaabDesktopandMobile",  # Change to your device name
        # Replace with the path to your APK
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

    # Initialize the Appium driver
    driver = webdriver.Remote(appium_server_url, desired_caps)

    yield driver  # Provide the driver object to all test cases

    # Teardown: Quit the driver at the end of the session
    driver.quit()
