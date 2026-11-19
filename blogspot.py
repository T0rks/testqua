import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()

time.sleep(0.5)
driver.get('https://testautomationpractice.blogspot.com/')
time.sleep(0.5)
driver.maximize_window()
time.sleep(0.5)
driver.find_element(By.ID, "name").send_keys("Jhanna Consolacion")
time.sleep(0.5)
driver.find_element(By.ID, "email").send_keys("Jhannaturks@gmail.com")
time.sleep(0.5)
driver.find_element(By.ID, "phone").send_keys("096912872316")
time.sleep(0.5)
driver.find_element(By.ID, "textarea").send_keys("Tugas Pardo, Cebu City")
time.sleep(0.5)
driver.find_element(By.ID, "female").click()
time.sleep(0.5)
driver.find_element(By.ID, "sunday").click()
time.sleep(0.5)
driver.find_element(By.ID, "monday").click()
time.sleep(0.5)
driver.find_element(By.ID, "tuesday").click()
time.sleep(0.5)
driver.find_element(By.ID, "wednesday").click()
time.sleep(0.5)
driver.find_element(By.ID, "thursday").click()
time.sleep(0.5)
driver.find_element(By.ID, "friday").click()
time.sleep(0.5)
driver.find_element(By.ID, "saturday").click()
time.sleep(0.5)
country_dropdown = driver.find_element(By.ID, "country")
select = Select(country_dropdown)
select.select_by_visible_text("china")
time.sleep(0.5)
colors_dropdown = driver.find_element(By.ID, "colors")
select_colors = Select(colors_dropdown)
select.select_by_visible_text("green")
time.sleep(0.5)
sorted_dropdown = driver.find_element(By.ID, "animals")
select_animals = Select(sorted_dropdown)
select_animals.select_by_visible_text("cat")
time.sleep(0.5)
date_picker_1 = driver.find_element(By.ID,"datepicker")
date_picker_1.send_keys("08/09/2006")
date_picker_1.send_keys(Keys.ENTER)
time.sleep(0.5)
date_picker_2 = driver.find_element(By.ID, "txtdate")
date_picker_2.send_keys("11/19/2026")
date_picker_2.send_keys(Keys.ENTER)
time.sleep(0.5)

time.sleep(2)
driver.quit()







