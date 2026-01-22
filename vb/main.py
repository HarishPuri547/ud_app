from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
import time

URL = input("Enter the Video URL >> ")
DRIVERS = int(input("Number of Drivers (Windows) >> "))
driver = []

for i in range(DRIVERS):
    service = Service(ChromeDriverManager().install())
    d = webdriver.Chrome(service=service)
    driver.append(d)

    d.get(URL)
    action = ActionChains(d)
    action.send_keys(Keys.SPACE)
    action.perform()
