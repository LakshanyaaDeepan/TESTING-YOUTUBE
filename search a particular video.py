from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

driver.get("https://www.youtube.com/")

time.sleep(3)

search_box = driver.find_element(By.NAME, "search_query")

search_box.send_keys("Python Selenium tutorial")

search_box.send_keys(Keys.RETURN)

time.sleep(5)

videos = driver.find_elements(By.ID, "video-title")

print("Top search results:")
for video in videos[:5]:   
    print(video.text)

driver.quit()
