import time

import pytest
from selenium import webdriver
from Login.Login import LoginPage
from Login.Dashboard import DashboardPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


class TestZenPortal:

    def test_validate_elements(self, driver):

        login_pg = LoginPage(driver)
        driver.get("https://www.zenclass.in/login")
        assert login_pg.is_input_boxes_displayed(), "Input fields are missing"
        assert driver.find_element(*login_pg.login_button).is_enabled(), "Submit button is disabled"

    def test_successful_login_logout(self, driver):

        login_pg = LoginPage(driver)
        dashboard_pg = DashboardPage(driver)
        driver.get("https://www.zenclass.in/login")
        login_pg.enter_username("ashikakandasamy06@gmail.com")
        login_pg.enter_password("Positive@25")
        login_pg.click_login()
        print("login Validation successful")
        #Validating Logout
        dashboard_pg.logout()

    def test_unsuccessful_login(self, driver):

        login_pg = LoginPage(driver)
        driver.get("https://www.zenclass.in/login")
        login_pg.enter_username("zen@gmail.com")
        login_pg.enter_password("pass1234")
        login_pg.click_login()
        print("login Validation unsuccessful")
        # Verify we stay on the login page or see an error
        assert "login" in driver.current_url