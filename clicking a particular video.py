from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


driver = webdriver.Chrome()
driver.maximize_window()


driver.get("https://www.youtube.com/")
time.sleep(3)


search_box = driver.find_element(By.NAME, "search_query")
search_box.send_keys("Python Selenium tutorial")
search_box.send_keys(Keys.RETURN)

time.sleep(5)  


videos = driver.find_elements(By.ID, "video-title")


if len(videos) >= 3:
    print("Clicking on 3rd video:", videos[2].text)
    videos[2].click()
else:
    print("Less than 3 videos found!")


time.sleep(20)
driver.quit()

