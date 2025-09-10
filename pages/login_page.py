from selenium.webdriver.common.by import By
from utils.locaters import Locator
from utils.base_element import BaseElement
from pages.base_page import BasePage

class LoginPage(BasePage):
    @property
    def username(self):
        locator = Locator(By.NAME, "username")
        return BaseElement(self.driver, locator)

    @property
    def password(self):
        locator = Locator(By.NAME, "password")
        return BaseElement(self.driver, locator)

    @property
    def login_button(self):
        locator = Locator(By.XPATH, "//button[@type='submit']")
        return BaseElement(self.driver, locator)

    def login(self, user, pwd):
        self.username.send_keys(user)
        self.password.send_keys(pwd)
        self.login_button.click()
