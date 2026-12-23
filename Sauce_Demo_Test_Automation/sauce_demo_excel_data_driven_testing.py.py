"""
This is a selenium automation python program to automate the testing the elements and functions of sauce-demo.myshopfy.com 
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait 
from selenium.webdriver.support import expected_conditions as EC 
import time
import random
from openpyxl import load_workbook

workbook = load_workbook("Sauce Demo Labs Input Data.xlsx")
login_sheet = workbook["logIn Details"]
customer_sheet = workbook["Customer Details"]
customer_data = []
for row in range(2,customer_sheet.max_row+1):
    first_name = customer_sheet.cell(row,1).value
    last_name = customer_sheet.cell(row,2).value
    zip_code = customer_sheet.cell(row,3).value
    customer_data.append([first_name,last_name,zip_code])
login_data = []
for row in range(2,login_sheet.max_row+1):
    username = login_sheet.cell(row,1).value
    password = login_sheet.cell(row,2).value
    login_data.append([username,password])

class TestingSauceDemo:
    """
    Main class with specific functions for every field.
    """
    def __init__(self,driver,wait):
        self.driver = driver
        self.wait = wait
    def logIn(self,username,password):
        """
        Log In function : requirements - (username,password)
        """
        self.wait.until(EC.presence_of_element_located((By.ID,"user-name"))).clear()
        time.sleep(1)
        self.wait.until(EC.presence_of_element_located((By.ID,"user-name"))).send_keys(username)
        time.sleep(1)
        self.wait.until(EC.presence_of_element_located((By.NAME,"password"))).clear()
        time.sleep(1)
        self.wait.until(EC.presence_of_element_located((By.NAME,"password"))).send_keys(password)
        time.sleep(1)
        self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"btn_action"))).click()
        time.sleep(3)
    def add_to_cart(self):
        
        carts = ["add-to-cart-sauce-labs-backpack" ,"add-to-cart-sauce-labs-bike-light" ,"add-to-cart-sauce-labs-bolt-t-shirt" ,"add-to-cart-sauce-labs-fleece-jacket","add-to-cart-sauce-labs-onesie","add-to-cart-test.allthethings()-t-shirt-(red)"]
        index = 0
        while index<len(carts):
            self.wait.until(EC.element_to_be_clickable((By.ID,carts[index]))).click()
            time.sleep(1)
            index+=1
            
    def open_cart(self):
        
        self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"shopping_cart_link"))).click()
        time.sleep(1)
    
    def check_out(self):

        time.sleep(1)
        self.wait.until(EC.element_to_be_clickable((By.NAME,"checkout"))).click()
        time.sleep(1)
        
    def customer_details(self,first_name,last_name,zip_code):
    
        self.wait.until(EC.presence_of_element_located((By.NAME,"firstName"))).clear()
        self.wait.until(EC.presence_of_element_located((By.NAME,"firstName"))).send_keys(first_name)
        self.wait.until(EC.presence_of_element_located((By.XPATH,"//*[@id='last-name']"))).clear()
        self.wait.until(EC.presence_of_element_located((By.XPATH,"//*[@id='last-name']"))).send_keys(last_name)
        self.wait.until(EC.presence_of_element_located((By.ID,"postal-code"))).clear()
        self.wait.until(EC.presence_of_element_located((By.ID,"postal-code"))).send_keys(zip_code)
        time.sleep(1)
        self.wait.until(EC.element_to_be_clickable((By.ID,"continue"))).click()
        time.sleep(1)
    
    def finish(self):
    
        self.wait.until(EC.element_to_be_clickable((By.ID, "finish"))).click()
        message = self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))).text
        assert message == "Thank you for your order!"
        print("Finish completed")
    def backtohome(self):
        
        time.sleep(1)
        self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"btn_small"))).click()
        time.sleep(1)

    def logout(self):
       
        self.wait.until(EC.element_to_be_clickable((By.ID,"react-burger-menu-btn"))).click()
        time.sleep(1)
        self.wait.until(EC.element_to_be_clickable((By.ID,"logout_sidebar_link"))).click()
        print("Testing Completed...")
        
        
def test_login():
    try:
        driver = webdriver.Chrome()
        wait = WebDriverWait(driver,10)
        driver.get("https://www.saucedemo.com/")
        driver.maximize_window()
        obj = TestingSauceDemo(driver,wait)
        for data in login_data:
            username,password = data[0],data[1]
            obj.logIn(username,password)
            print("-"*46)
            if "inventory.html" in driver.current_url:
                print(f"{username} -> Login Successfull")
                obj.logout()
            else:
                print(f"{username} -> Login Failed")
                print("Error:")
                error = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR,"[data-test='error']"))).text
                print(error)
            
    except Exception as e:
        print(e)
    finally:
        driver.quit()
def test_customer_details():
    try:
        driver = webdriver.Chrome()
        wait = WebDriverWait(driver,10)
        driver.get("https://www.saucedemo.com/")
        driver.maximize_window()
        obj = TestingSauceDemo(driver,wait)
      
        username,password = "standard_user","secret_sauce"
        for data in customer_data:
            obj.logIn(username,password)
            print("-"*46)
            if "inventory.html" in driver.current_url:
                print(f"{username} -> Login Successfull")
                obj.open_cart()
                obj.check_out()
                first_name,last_name,zip_code = data[0],data[1],data[2]
                obj.customer_details(first_name,last_name,zip_code)
                if "checkout-step-two" in driver.current_url:
                    print("Customer Details Successfull")
                    print(f"Customer Details {first_name}{last_name} , {zip_code}")
                else:
                    print("Customer Details Failed")
                obj.logout()
            else:
                print(f"{username} -> Login Failed")
                print("Error:")
                error = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR,"[data-test='error']"))).text
                print(error)
            
    except Exception as e:
        print(e)
    finally:
        driver.quit()
test_login()
test_customer_details()       

