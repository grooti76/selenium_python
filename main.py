from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
import os

# Set up the WebDriver (headless optional)
options = webdriver.ChromeOptions()
# options.add_argument("--headless")  # Uncomment if you want to run headless

driver = webdriver.Chrome(options=options)

try:
    # Load the local HTML file
    file_path = "file://" + os.path.abspath("testpage.html")
    driver.get(file_path)

    # 1. Select an option from the dropdown
    dropdown = Select(driver.find_element(By.ID, "testDropdown"))
    dropdown.select_by_visible_text("Option 1")

    # 2. Click the button to show an alert
    driver.find_element(By.XPATH, "//button[text()='Show Alert']").click()
    
    # Switch to the alert and accept it
    alert = driver.switch_to.alert
    alert.accept()

    # 3. Click the link to open a new tab
    driver.find_element(By.ID, "newTabLink").click()

    # Switch to the new tab
    original_window = driver.current_window_handle
    for handle in driver.window_handles:
        if handle != original_window:
            driver.switch_to.window(handle)
            break

    # 4. Use a fluent wait to confirm an element is visible (in this case, just the body of the new tab)
    wait = WebDriverWait(driver, 10, poll_frequency=1, ignored_exceptions=[NoSuchElementException])
    element = wait.until(EC.visibility_of_element_located((By.TAG_NAME, "body")))

    print("All interactions completed successfully.")

finally:
    driver.quit()
