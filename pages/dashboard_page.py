from selenium.webdriver.common.by import By
from utils.locaters import Locator
from utils.base_element import BaseElement
from pages.base_page import BasePage
import time

class DashboardPage(BasePage):
    @property
    def profile_icon(self):
        return BaseElement(self.driver, Locator(By.CLASS_NAME, "oxd-userdropdown-tab"))

    @property
    def logout_button(self):
        return BaseElement(self.driver, Locator(By.LINK_TEXT, "Logout"))

    def logout(self):
        self.profile_icon.click()
        time.sleep(1)
        self.logout_button.click()
        print("Logged out successfully")
