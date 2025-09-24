from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time


# 1. Setup Chrome Browser
print("Setting up Chrome browser...")
chrome_options = Options()
prefs = {
    "profile.default_content_setting_values.notifications": 1  # 1 = Allow notifications, 2 = Block
}
chrome_options.add_experimental_option("prefs", prefs)

# Launch Chrome browser with options
driver = webdriver.Chrome(options=chrome_options) 
driver.maximize_window()
print("Chrome launched successfully.")

# 2. Open Login Page
print("Opening login page...")
driver.get("https://uat.skyeairops.tech/operator/cod")
time.sleep(2)

print("Page Title:", driver.title)

# 3. Login to the Portal
print("Entering username...")
username = driver.find_element(By.ID, value="emailId")
username.send_keys("atul.tiwari@skyeair.tech")
time.sleep(2)

print("Entering password...")
password = driver.find_element(By.ID, value="floatingPassword")
password.send_keys("Atul@123")
time.sleep(2)

print("Clicking login button...")
Login = driver.find_element(By.XPATH, '//button[@class="btn btn-lg btn-primary btn-login mb-2"]')
Login.click()
time.sleep(5)

# (//button[@class="btn btn-outline-secondary f-14"])[1]

#for clicking on skyewalker module
skyewalker = driver.find_element(By.XPATH, "//span[text()='SkyeWalker']")
skyewalker.click()
time.sleep(3)

# For clicking on pending 
pending = driver.find_elements(By.XPATH, '//div[@class="mat-tab-label-content"]')
pending[1].click()
time.sleep(3)

# For clicking on mark as closed
closed = driver.find_elements(By.XPATH, '//button[@class="btn btn-outline-secondary f-14"]')
closed[1].click()
time.sleep(4)

# For clicking on confirm and Cancel Button
confirm = driver.find_element(By.XPATH,'//button[text() = "Confirm"]')
confirm.click()
time.sleep(4)

# cancel = driver.find_element(By.XPATH, '//button[text() = "Cancel"]')
# cancel.click()
# time.sleep(3)
