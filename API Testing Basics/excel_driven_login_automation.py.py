from selenium import webdriver
from selenium.webdriver.common.by import By
from openpyxl import load_workbook
import time
import random
workbook = load_workbook("Sauce Demo Labs Input data.xlsx")
sheet = workbook.active

driver = webdriver.Chrome()

rows = sheet.max_row

for i in range(2, rows+1):

    username = sheet.cell(i,1).value
    password = sheet.cell(i,2).value

    driver.get("https://practicetestautomation.com/practice-test-login/")

    driver.find_element(By.ID,"username").send_keys(username)
    driver.find_element(By.ID,"password").send_keys(password)

    driver.find_element(By.ID,"submit").click()

    time.sleep(2)

    if "logged-in-successfully" in driver.current_url:
        sheet.cell(i,3).value="PASS"
    else:
        sheet.cell(i,3).value="FAIL"
try:
    workbook = load_workbook("login_data.xlsx")
except:
     workbook.save("login_data.xlsx")

sheet = workbook.active
rows = sheet.max_row
driver.quit()
for i in range(2, rows+1):

    username = sheet.cell(i,1).value
    password = sheet.cell(i,2).value
    status = sheet.cell(i,3).value
    print(username,password,status)