from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Launch browser
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open website
driver.get("https://www.saucedemo.com")

driver.maximize_window()


# Login
driver.find_element(By.ID, "user-name").send_keys("standard_user")
time.sleep(5)

driver.find_element(By.ID, "password").send_keys("secret_sauce")
time.sleep(3)

driver.find_element(By.ID, "login-button").click()
time.sleep(3)

# Add product to cart
driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
time.sleep(3)
# Open cart
driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
time.sleep(3)

# Click checkout
driver.find_element(By.ID, "checkout").click()
time.sleep(3)

# Fill checkout form
driver.find_element(By.ID, "first-name").send_keys("Varshini")
time.sleep(3)
driver.find_element(By.ID, "last-name").send_keys("R")
time.sleep(3)
driver.find_element(By.ID, "postal-code").send_keys("575001")
time.sleep(3)

# Continue
driver.find_element(By.ID, "continue").click()
time.sleep(3)

# Finish purchase
driver.find_element(By.ID, "finish").click()
time.sleep(3)

# Verify success message
success_text = driver.find_element(By.CLASS_NAME, "complete-header").text

print("Order Status:", success_text)

# Wait for few seconds
time.sleep(20)

# Close browser
driver.quit()