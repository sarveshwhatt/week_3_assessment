from selenium.webdriver import Edge, EdgeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Configure Edge browser options
options = EdgeOptions()
options.add_experimental_option("detach", True)

# Launch browser instance
driver = Edge(options=options)
driver.maximize_window()
driver.get("https://www.myntra.com/")  # Open Myntra website

# Initialize waits and actions
wait = WebDriverWait(driver, 20)
actions = ActionChains(driver)

# Locate and hover on "Men" section
men_tab = wait.until(EC.visibility_of_element_located(
    (By.XPATH, "//a[text()='Men']")
))
actions.move_to_element(men_tab).pause(2).perform()

# Click on "Jackets" under Men category
jackets_link = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//a[text()='Jackets']")
))
jackets_link.click()

# Locate filter panel container
filter_panel = wait.until(EC.presence_of_element_located(
    (By.XPATH, "//div[contains(@class,'vertical-filters-filters')]")
))

# Scroll inside filter panel to load all options
driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", filter_panel)

# Locate Roadster brand checkbox input
brand = wait.until(EC.presence_of_element_located(
    (By.XPATH, "//input[@value='Roadster']")
))

# Find corresponding label element for clicking
label = brand.find_element(By.XPATH, "./ancestor::label")

# Click brand using JavaScript to avoid interception
driver.execute_script("arguments[0].click();", label)

# Locate and select Black color filter
color = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//label[contains(.,'Black')]")
))
color.click()

# Open sort dropdown
sort = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//div[contains(@class,'sort-sortBy')]")
))
sort.click()

# Select "Popularity" sorting option
popularity = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//label[text()='Popularity']")
))
popularity.click()

# Get list of products displayed
products = wait.until(EC.presence_of_all_elements_located(
    (By.XPATH, "//li[contains(@class,'product-base')]")
))

# Click on the first product
products[0].click()

# Switch to newly opened product tab
driver.switch_to.window(driver.window_handles[1])

# Select available size option
size = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[contains(@class,'size-buttons-size-button')]")
))
size.click()

# Click on "Add to Bag" button
add_to_bag = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//div[text()='ADD TO BAG']")
))
add_to_bag.click()


