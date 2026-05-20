print("STEP 1: Script started")

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

print("STEP 2: Imports done")

# Chrome options
chrome_options = Options()
chrome_options.add_argument("--start-maximized")

# Keep browser open after script ends
chrome_options.add_experimental_option("detach", True)

# Launch browser
driver = webdriver.Chrome(options=chrome_options)

print("STEP 3: Browser launched")

# Open website
driver.get("https://www.saucedemo.com/")

print("STEP 4: Website opened")

time.sleep(2)

# Login
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

print("STEP 5: Login clicked")

time.sleep(5)

driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
driver.find_element(By.CSS_SELECTOR, ".shopping_cart_link").click()

driver.find_element(By.XPATH, "//button[@id='remove-sauce-labs-backpack']").click()

print("STEP 6: Script completeed")