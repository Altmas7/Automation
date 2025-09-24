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

# 4. Navigate to Deliveries
print("Navigating to 'Deliveries' menu...")
deliveries = driver.find_element(By.XPATH, "//span[text()='Deliveries']")
deliveries.click()
time.sleep(7)

# 5. Select 'Ship Rocket' from Dropdown
print("Selecting 'Ship Rocket' from dropdown...")
wait = WebDriverWait(driver, 10)

# Click dropdown arrow
arrow = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[contains(@class, 'mat-select-arrow')]")))
arrow.click()
time.sleep(5)

# Wait for dropdown panel to load
dropdown_panel = wait.until(EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'mat-select-panel')]")))

# Scroll to make sure all options load
for _ in range(5):  
    driver.execute_script("arguments[0].scrollTop += 100", dropdown_panel)
    time.sleep(1)

# Select "Ship Rocket" option
ship_rocket_option = wait.until(EC.visibility_of_element_located(
    (By.XPATH, "//span[text()=' Ship Rocket ']")))
ship_rocket_option.click()
time.sleep(3)

# 6. Select Checkboxes
print("Selecting checkboxes...")
checkboxes = driver.find_elements(By.CSS_SELECTOR, "input.form-check-input")

# Example: Click on specific checkboxes (2nd and 3rd)
checkboxes[1].click()
time.sleep(3)
# checkboxes[2].click()
# time.sleep(5)

# 7. Bulk Assignment
print("Clicking 'Bulk' button...")
bulk = driver.find_element(By.XPATH, '//button[@class="bulk-btn f-10"]')
bulk.click()
time.sleep(3)

# 8. Select Assign via road
print("Selecting Assign via road...")
wait = WebDriverWait(driver, 10)
dropdowns = wait.until(EC.presence_of_all_elements_located(
    (By.XPATH, '//div[contains(@class, "mat-select-arrow")]')
))

# Click 3rd dropdown (Pickup location)
dropdowns[2].click()
time.sleep(3)

# Select 3rd option from dropdown
Assign = driver.find_element(By.XPATH,'(//span[@class="mat-option-text"])[3]')
Assign.click()
time.sleep(3)

# 9. Select Rider
print("Selecting rider...")
rider =  wait.until(EC.presence_of_all_elements_located(
    (By.XPATH, '//div[contains(@class, "mat-select-arrow")]')
))
rider[4].click()
time.sleep(3)

# Select 2nd rider option
tech = driver.find_element(By.XPATH, '(//span[@class="mat-option-text"])[3]')
tech.click()
time.sleep(5)

# 10. Submit Assignment
print("Submitting assignment...")
submit = driver.find_element(By.XPATH, '//span[@class="ng-star-inserted"]')
submit.click()
time.sleep(5)

# 11. Close Browser
print("Closing browser...")
driver.quit()
print("Script finished successfully!")