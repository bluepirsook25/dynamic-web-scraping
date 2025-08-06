from selenium import webdriver


driver = webdriver.Chrome()
driver.get("https://www.google.com")
print((f"page title is: {driver.title}"))
driver.quit()