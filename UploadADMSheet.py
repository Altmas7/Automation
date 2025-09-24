from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time

try:
    
    # 1. Setup Chrome Browser
    
    print(" Setting up Chrome browser...")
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
    
    print(" Entering username...")
    username = driver.find_element(By.ID, value="emailId")
    username.send_keys("atul.tiwari@skyeair.tech")
    time.sleep(2)

    print(" Entering password...")
    password = driver.find_element(By.ID, value="floatingPassword")
    password.send_keys("Atul@123")
    time.sleep(2)

    print("Clicking login button...")
    Login = driver.find_element(By.XPATH, '//button[@class="btn btn-lg btn-primary btn-login mb-2"]')
    Login.click()
    time.sleep(3)


    element = driver.find_element(By.XPATH, "//mat-icon[text()='keyboard_arrow_down']")
    element.click()
    print("Clicked")
    time.sleep(3)

    # Select Schedule Flight via excel button
    element = driver.find_element(By.XPATH, "//button[contains(., 'Schedule Flight Via Excel')]")
    element.click()
    print(" Schedule Flight Via Excel ")
    time.sleep(3)

    # Step 3: Select "Flipkart" from dropdown
    org = Select(driver.find_element(By.XPATH, "//select[@aria-label='Select Organization'][1]"))
    org.select_by_visible_text("Flipkart -- Flipkart-00001")
    print("Flipkart selected from dropdown.")
    time.sleep(2)

    # Select hub-089 From dropdown 
    hub = Select(driver.find_element(By.XPATH, "//select[@aria-label='Select Organization'][2]"))
    hub.select_by_visible_text("HubMan2 -- HB089")
    time.sleep(2)


    print("Waiting for amount input to appear...")

    wait = WebDriverWait(driver, 60)  # give more time after upload
    amount_input = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='0' and @type='number']"))
    )

    print("Amount input found")
    amount_input.clear()
    amount_input.send_keys("100")

    schedule_btn = driver.find_element(By.XPATH, "//button[normalize-space()='Schedule Flight']")
    schedule_btn.click()
    time.sleep(40)

except Exception as e:
    print("An error occurred during automation:")
    print(str(e))