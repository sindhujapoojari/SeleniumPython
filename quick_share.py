
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep

options = UiAutomator2Options()
options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.device_name = "Pixel 10"
options.udid = "4B221FDCR0007Y"
options.no_reset = True

driver = webdriver.Remote(
    "http://127.0.0.1:4723",
    options=options
)
driver.activate_app("com.android.settings")

# Step 2: Click the Settings search bar
search_bar = WebDriverWait(driver, 15).until(
    EC.element_to_be_clickable((
        AppiumBy.XPATH,
        "//*[@text='Search Settings' or @content-desc='Search Settings']"
    ))
)

search_bar.click()

sleep(2)
# Step 2: Type Quick Share
search_box = WebDriverWait(driver, 15).until(
    EC.visibility_of_element_located((
        AppiumBy.CLASS_NAME,
        "android.widget.EditText"
    ))
)
# Wait for the exact Quick Share search result
quick_share = WebDriverWait(driver, 15).until(
    EC.element_to_be_clickable((
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().text("Quick Share")'
    ))
)

# Click Quick Share
quick_share.click()
who_can_share = WebDriverWait(driver, 15).until(
    EC.element_to_be_clickable((
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().textContains("Who can share with you")'
    ))
)

# Click Who can share with you
who_can_share.click()
# Wait for the Everyone for 10 minutes option
everyone = WebDriverWait(driver, 15).until(
    EC.element_to_be_clickable((
        AppiumBy.XPATH,
        "//android.widget.TextView[@text='Everyone for 10 minutes']/.."
    ))
)
# Wait for the Back button
back_button = WebDriverWait(driver, 15).until(
    EC.element_to_be_clickable((
        AppiumBy.ACCESSIBILITY_ID,
        "Back"
    ))
)

# Click Back
back_button.click()
# Click Everyone for 10 minutes
everyone.click()

# Wait for the Send button
send_button = WebDriverWait(driver, 15).until(
    EC.element_to_be_clickable((
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().text("Send")'
    ))
)

# Click Send
send_button.click()
# Wait for the Select button
select_button = WebDriverWait(driver, 15).until(
    EC.element_to_be_clickable((
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().text("Select")'
    ))
)

# Click Select
select_button.click()
# Wait for the first JPG file
file_to_select = WebDriverWait(driver, 15).until(
    EC.element_to_be_clickable((
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().text("PXL_20260528_044934518 (1).JPG")'
    ))
)

# Click the file
file_to_select.click()

sleep(3)

# Wait for the MacBook Pro device
macbook = WebDriverWait(driver, 15).until(
    EC.element_to_be_clickable((
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().textContains("MacBook Pro")'
    ))
)

# Click MacBook Pro
macbook.click()


sleep(5)

print("Current package:", driver.current_package)
print("Current activity:", driver.current_activity)
print(driver.page_source)

input("Press Enter to close...")
driver.quit()
