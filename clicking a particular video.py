from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Setup Chrome driver
driver = webdriver.Chrome()
driver.maximize_window()

# Open YouTube
driver.get("https://www.youtube.com/")
time.sleep(3)

# Find the search box and enter topic
search_box = driver.find_element(By.NAME, "search_query")
search_box.send_keys("Python Selenium tutorial")
search_box.send_keys(Keys.RETURN)

time.sleep(5)  # wait for results to load

# Get all video results
videos = driver.find_elements(By.ID, "video-title")

# Check if at least 3 videos exist
if len(videos) >= 3:
    print("Clicking on 3rd video:", videos[2].text)
    videos[2].click()
else:
    print("Less than 3 videos found!")

# Let the video play for 20 seconds before quitting
time.sleep(20)
driver.quit()
