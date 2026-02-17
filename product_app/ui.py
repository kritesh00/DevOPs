import time
from selenium import webdriver
from selenium.webdriver.common.by import By
#from .models import Products


driver = webdriver.Chrome()
driver.get("http://127.0.0.1:8000/")
time.sleep(2)

driver.find_element(By.NAME,"name").send_keys("Laptop")
time.sleep(2)

driver.find_element(By.NAME,"price").send_keys("1000")
time.sleep(2)

driver.find_element(By.TAGNAME,"button").click()

Products.objects.filter(name="Laptop",price=1000).delete()

driver.quit()