from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://www.python.org")

element = driver.find_element("id", "id-search-field")
element.send_keys("web Automation") \
sleep(3)
driver.quit()

#located_element_by_xpath