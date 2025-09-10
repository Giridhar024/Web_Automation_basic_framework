from selenium.webdriver.common.by import By
from utils.locaters import Locator
from utils.base_element import BaseElement
from pages.base_page import BasePage
import time

class PimPage(BasePage):
    @property
    def pim_menu(self):
        return BaseElement(self.driver, Locator(By.LINK_TEXT, "PIM"))

    @property
    def add_employee(self):
        return BaseElement(self.driver, Locator(By.LINK_TEXT, "Add Employee"))

    @property
    def employee_list(self):
        return BaseElement(self.driver, Locator(By.LINK_TEXT, "Employee List"))

    @property
    def first_name(self):
        return BaseElement(self.driver, Locator(By.NAME, "firstName"))

    @property
    def last_name(self):
        return BaseElement(self.driver, Locator(By.NAME, "lastName"))

    @property
    def save_button(self):
        return BaseElement(self.driver, Locator(By.XPATH, "//button[@type='submit']"))

    @property
    def search_box(self):
        return BaseElement(self.driver, Locator(By.XPATH, "//input[@placeholder='Type for hints...']"))

    @property
    def search_button(self):
        return BaseElement(self.driver, Locator(By.XPATH, "//button[@type='submit']"))

    def add_employee_record(self, fname, lname):
        self.add_employee.click()
        self.first_name.send_keys(fname)
        self.last_name.send_keys(lname)
        self.save_button.click()
        time.sleep(2)

    def verify_employee(self, name):
        self.employee_list.click()
        self.search_box.send_keys(name)
        self.search_button.click()
        time.sleep(2)
        if name in self.driver.page_source:
            print(f"{name} - Name Verified")
            return True
        return False
