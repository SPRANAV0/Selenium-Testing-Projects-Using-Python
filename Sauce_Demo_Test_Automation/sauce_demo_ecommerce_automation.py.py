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
class TestingSauceDemo:
    """
    Main class with specific functions for every field.
    """
    def __init__(self):
        self.driver = webdriver.Chrome()
        self.wait = WebDriverWait(self.driver,10)
    def logIn(self,url,username,password):
        """
        Log In function : requirements - (url,email,password)
        """
        try:
            self.driver.get(url)
            self.driver.maximize_window()
            time.sleep(2)
            self.wait.until(EC.presence_of_element_located((By.ID,"user-name"))).send_keys(username)
            time.sleep(1)
            self.wait.until(EC.presence_of_element_located((By.NAME,"password"))).send_keys(password)
            time.sleep(1)
            self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"btn_action"))).click()
            time.sleep(5)
            self.add_to_cart()
        except Exception as e:
            print(e)
            self.driver.quit()
            
    def add_to_cart(self):
        try:
            carts = ["add-to-cart-sauce-labs-backpack" ,"add-to-cart-sauce-labs-bike-light" ,"add-to-cart-sauce-labs-bolt-t-shirt" ,"add-to-cart-sauce-labs-fleece-jacket","add-to-cart-sauce-labs-onesie","add-to-cart-test.allthethings()-t-shirt-(red)"]
            index = 0
            while index<len(carts):
                self.wait.until(EC.element_to_be_clickable((By.ID,carts[index]))).click()
                time.sleep(2)
                index+=1
            self.open_cart()
        except Exception as e:
            print(e)
            self.driver.quit()
            
    def open_cart(self):
        try:
            self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"shopping_cart_link"))).click()
            time.sleep(3)
            self.check_out()
        except Exception as e:
            print(e)
            self.driver.quit()
    def check_out(self):
        try:
            time.sleep(4)
            self.wait.until(EC.element_to_be_clickable((By.NAME,"checkout"))).click()
            time.sleep(2)
            self.customer_details()
        except Exception as e:
            print(e)
            self.driver.quit()
    def customer_details(self):
        try:
            f_name = input("First Name: ")
            time.sleep(1)
            l_name = input("Last Name: ")
            time.sleep(1)
            zip_code = int(input("Postal Code: "))
            time.sleep(5)
            self.wait.until(EC.presence_of_element_located((By.NAME,"firstName"))).send_keys(f_name)
        
            self.wait.until(EC.presence_of_element_located((By.XPATH,"//*[@id='last-name']"))).send_keys(l_name)
            
            self.wait.until(EC.presence_of_element_located((By.ID,"postal-code"))).send_keys(zip_code)
            time.sleep(3)
            self.wait.until(EC.element_to_be_clickable((By.ID,"continue"))).click()
            time.sleep(3)
            self.finish()
        except Exception as e:
            print(e)
            self.driver.quit()
    def finish(self):
        try:
            self.wait.until(EC.element_to_be_clickable((By.ID, "finish"))).click()
        except:
            print("Cannot Click the finish button")
            self.driver.quit()
        try:
            message = self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))).text
        
            assert message == "Thank you for your order!"
        
            self.backtohome()
        except:
            print("Cannot get the message")
    def backtohome(self):
        try:
            time.sleep(5)
            self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"btn_small"))).click()
            time.sleep(3)
            self.logout()
        except Exception as e:
            print(e)
            self.driver.quit()
    def logout(self):
        try:
            self.wait.until(EC.element_to_be_clickable((By.ID,"react-burger-menu-btn"))).click()
            time.sleep(3)
            self.wait.until(EC.element_to_be_clickable((By.ID,"logout_sidebar_link"))).click()
            print("Testing Completed...")
            self.driver.quit()
        except Exception as e:
            print(e)
            self.driver.quit()
obj = TestingSauceDemo()
url = "https://saucedemo.com/"
usernames = ["standard_user","locked_out_user","problem_user","performance_glitch_user","error_user","visual_user"]
username = random.choice(usernames)
password = "secret_sauce"
assert obj.logIn(url,username,password)
