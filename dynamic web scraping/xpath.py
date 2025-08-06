from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://www.python.org
#located_element_by_xpath
element = driver.find_element("xpath", "//input[@name='q']")
element.send_keys("Selenium WebDriver")
time.sleep(3)
driveer.quit()