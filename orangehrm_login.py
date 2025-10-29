from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

# Chrome options
options = Options()
options.add_argument("--disable-infobars")
options.add_argument("--disable-extensions")
options.add_argument("--start-maximized")

# Start Chrome
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# Open OrangeHRM demo
driver.get("https://opensource-demo.orangehrmlive.com/")
time.sleep(2)  # wait for page to load

# Enter credentials using updated locators
driver.find_element(By.NAME, "username").send_keys("Admin")
driver.find_element(By.NAME, "password").send_keys("admin123")

# Click login button
driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(3)

# Validate login
if "dashboard" in driver.current_url:
    print("✅ Login successful. Test Passed!")
else:
    print("❌ Login failed. Test Failed!")

# Close browser
driver.quit()
