from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.youtube.com/")
time.sleep(5)

shorts_button = driver.find_element(By.XPATH, "//a[@title='Shorts']")
shorts_button.click()
time.sleep(5)

for i in range(5):
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ARROW_DOWN)
    time.sleep(2)

print("Moved to Shorts and scrolled successfully!")

time.sleep(5)
driver.quit()
