"""
This is a Selenium automation Python program to automate
the testing of elements and functions of saucedemo.com.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import openpyxl
import pytest
import time

workbook = openpyxl.load_workbook(
    "Sauce Demo Labs Input Data.xlsx"
)

login_sheet = workbook["logIn Details"]
customer_sheet = workbook["Customer Details"]

login_data = []
customer_data = []

for row in range(2, login_sheet.max_row + 1):

    username = login_sheet.cell(row, 1).value
    password = login_sheet.cell(row, 2).value

    login_data.append([username, password])


for row in range(2, customer_sheet.max_row + 1):

    first_name = customer_sheet.cell(row, 1).value
    last_name = customer_sheet.cell(row, 2).value
    postal_code = customer_sheet.cell(row, 3).value

    customer_data.append([first_name, last_name, postal_code])

workbook.close()



class TestingDemoLabs:

    """
    Main class with specific functions for every field.
    """

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def login(self, username, password):

        self.wait.until(
            EC.presence_of_element_located(
                (By.ID, "user-name")
            )
        ).clear()

        self.wait.until(
            EC.presence_of_element_located(
                (By.ID, "user-name")
            )
        ).send_keys(username)
        time.sleep(1)
        self.wait.until(
            EC.presence_of_element_located(
                (By.ID, "password")
            )
        ).clear()

        self.wait.until(
            EC.presence_of_element_located(
                (By.ID, "password")
            )
        ).send_keys(password)
        time.sleep(1)
        self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "login-button")
            )
        ).click()

    def add_product_to_cart(self):

        carts = [
            "add-to-cart-sauce-labs-backpack",
            "add-to-cart-sauce-labs-bike-light",
            "add-to-cart-sauce-labs-bolt-t-shirt",
            "add-to-cart-sauce-labs-fleece-jacket",
            "add-to-cart-sauce-labs-onesie",
            "add-to-cart-test.allthethings()-t-shirt-(red)"
        ]

        index = 0

        while index < len(carts):

            self.wait.until(
                EC.element_to_be_clickable(
                    (By.ID, carts[index])
                )
            ).click()

            index += 1

        print("Add to Cart Successful")

    def open_cart(self):

        self.wait.until(
            EC.element_to_be_clickable(
                (By.CLASS_NAME, "shopping_cart_link")
            )
        ).click()
        print("Open Cart Successful")
    def checkout(self):

        self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "checkout")
            )
        ).click()
        print("Checkout Successful")

    def enter_customer_details(
        self, firstname, lastname, postalcode
    ):
        first_name = self.wait.until(
            EC.presence_of_element_located(
                (By.ID, "first-name")
            )
        )
        first_name.clear()
        if firstname is not None:
            first_name.send_keys(str(firstname))
        last_name = self.wait.until(
            EC.presence_of_element_located(
                (By.ID, "last-name")
            )
        )
        last_name.clear()
        if lastname is not None:
            last_name.send_keys(str(lastname))
        zip_code = self.wait.until(
            EC.presence_of_element_located(
                (By.ID, "postal-code")
            )
        )
        zip_code.clear()
        if postalcode is not None:
            zip_code.send_keys(str(postalcode))
        time.sleep(3)
        self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "continue")
            )
        ).click()
        print(f"Customer Details -> {firstname}, "
              f"{lastname}, {postalcode}")

    def finish_order(self):
        self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "finish")
            )
        ).click()
        message = self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "complete-header")
            )
        ).text
        assert message == "Thank you for your order!"
        print("Finish Successful")
    def backtohome(self):
        self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "back-to-products")
            )
        ).click()
        print("Back to Home Successful")

    def logout(self):

        self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "react-burger-menu-btn")
            )
        ).click()
        self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "logout_sidebar_link")
            )
        ).click()
        print("Logout Successful")
        
@pytest.mark.parametrize(
    "username,password",
    login_data
)
def test_login(username, password):

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get("https://www.saucedemo.com/")
        obj = TestingDemoLabs(driver)
        obj.login(username, password)

        obj.wait.until(
            lambda driver:
                "inventory.html" in driver.current_url
                or len(driver.find_elements(
                    By.CSS_SELECTOR, "[data-test='error']"
                )) > 0
        )

        if "inventory.html" in driver.current_url:

            print(username, "- LOGIN SUCCESS")

        else:

            error = driver.find_element(
                By.CSS_SELECTOR, "[data-test='error']"
            ).text

            print(username, "- LOGIN FAILED")
            print("Error:", error)

        assert "inventory.html" in driver.current_url, \
            f"Login failed for {username}"

    finally:

        driver.quit()

@pytest.mark.parametrize(
    "firstname,lastname,postalcode",
    customer_data
)
def test_customer(firstname, lastname, postalcode):

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get("https://www.saucedemo.com/")

        obj = TestingDemoLabs(driver)
        obj.login("standard_user", "secret_sauce")
        obj.wait.until(EC.url_contains("inventory.html"))
        obj.add_product_to_cart()
        obj.open_cart()
        obj.checkout()

        obj.enter_customer_details(
            firstname, lastname, postalcode
        )

        obj.wait.until(
            lambda driver:
                "checkout-step-two.html" in driver.current_url
                or driver.find_elements(
                    By.CSS_SELECTOR, "[data-test='error']"
                )
        )

        if "checkout-step-two.html" in driver.current_url:

            print(f"{firstname}, {lastname} -> Details Accepted")

            obj.finish_order()
            obj.backtohome()
            obj.logout()

        else:

            error = driver.find_element(
                By.CSS_SELECTOR, "[data-test='error']"
            ).text

            print(f"{firstname}, {lastname} -> Details Rejected")
            print("Error:", error)

            assert False, f"Customer details rejected: {error}"

    finally:
        driver.quit()