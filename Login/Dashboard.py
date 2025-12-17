from selenium.common import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait


class DashboardPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        self.popup = (By.XPATH,"//button[@class='custom-close-button']")
        self.profile_icon = (By.XPATH, "//img[@class='profile-click-icon']")
        self.logout_button = (By.XPATH, "//div[@class='user-profile-notify-container']//div[3]")

    def logout(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.popup)).click()
            self.wait.until(EC.element_to_be_clickable(self.profile_icon)).click()
            self.wait.until(EC.element_to_be_clickable(self.logout_button)).click()
            print("log out Validation Successful")
        except TimeoutException:
            print("Logout button not clickable/visible")