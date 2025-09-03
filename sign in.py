from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

EMAIL = ""
PASSWORD = ""

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.youtube.com/")
time.sleep(3)

# ✅ Find the "Sign in" button by its unique xpath
try:
    sign_in_btn = driver.find_element(By.XPATH, "//a[@aria-label='Sign in']")
    sign_in_btn.click()
    print("Clicked Sign in")
except:
    print("Sign in button not found")
    driver.quit()
    exit()

time.sleep(3)

# Enter email
email_box = driver.find_element(By.ID, "identifierId")
email_box.send_keys(EMAIL)
email_box.send_keys(Keys.RETURN)
time.sleep(3)

# Enter password
password_box = driver.find_element(By.NAME, "Passwd")
password_box.send_keys(PASSWORD)
password_box.send_keys(Keys.RETURN)

time.sleep(5)
print("Signed in successfully (if no CAPTCHA/OTP)")
