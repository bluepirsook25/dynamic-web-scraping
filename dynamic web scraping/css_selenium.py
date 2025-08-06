from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.get("https://www.python.org")

element = driver.find_element("css selector", "input.search-field")
element.send_keys("python")
time.sleep(3)
driver.quit()

#located_element_by_xpath