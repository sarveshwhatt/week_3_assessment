from time import sleep
from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Configure browser settings
browser_options = ChromeOptions()
browser_options.add_experimental_option("detach", True)

driver = Chrome(options=browser_options)

# Prepare browser
driver.maximize_window()
driver.get("https://www.shoppersstack.com/")

# Apply global wait for element loading
driver.implicitly_wait(10)

# Select APPLE category (second occurrence)
apple_section = driver.find_element(By.XPATH, "(//span[text()='APPLE'])[2]")
apple_section.click()

# Locate delivery input and provide pincode
pincode_input = driver.find_element(By.XPATH, "//input[@name='Check Delivery']")
pincode_input.send_keys("303030")

# Wait until 'Check' button becomes clickable and trigger it
explicit_wait = WebDriverWait(driver, 10)
check_btn = explicit_wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button[@id='Check']"))
)
check_btn.click()

# Pause briefly to observe result before closing
sleep(5)
driver.quit()

