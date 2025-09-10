import time
from selenium import webdriver
from pages.login_page import LoginPage
from pages.pim_page import PimPage
from pages.dashboard_page import DashboardPage

def test_orangehrm_full_flow():
    driver = webdriver.Chrome()
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    driver.maximize_window()

    # Login
    login = LoginPage(driver)
    login.login("Admin", "admin123")
    time.sleep(2)

    # PIM actions
    pim = PimPage(driver)
    pim.pim_menu.click()

    employees = [("John", "Doe"), ("Jane", "Smith"), ("Alex", "Brown")]
    for fname, lname in employees:
        pim.add_employee_record(fname, lname)

    for fname, lname in employees:
        assert pim.verify_employee(fname), f"{fname} not found"

    # Logout
    dashboard = DashboardPage(driver)
    dashboard.logout()

    driver.quit()
