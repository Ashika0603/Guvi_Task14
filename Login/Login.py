from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

        # Locators
        self.username_field = (By.XPATH, "//div[@class='email-input']//div[@class='MuiInputBase-root MuiOutlinedInput-root MuiInputBase-colorPrimary MuiInputBase-fullWidth MuiInputBase-formControl MuiInputBase-adornedEnd css-zozl7q']//input[@placeholder='Enter your mail']")
        self.password_field = (By.XPATH, "//div[@class='password-input']//div[@class='MuiInputBase-root MuiOutlinedInput-root MuiInputBase-colorPrimary MuiInputBase-fullWidth MuiInputBase-formControl MuiInputBase-adornedEnd css-zozl7q']//input[@placeholder='Enter your password ']")
        self.login_button = (By.XPATH, "//button[@type='submit']")

    def enter_username(self, username):
        try:
            field = self.wait.until(EC.visibility_of_element_located(self.username_field))
            field.clear()
            field.send_keys(username)
        except TimeoutException:
            raise NoSuchElementException("Username field not found within 10 seconds")

    def enter_password(self, password):
        field = self.wait.until(EC.visibility_of_element_located(self.password_field))
        field.clear()
        field.send_keys(password)

    def click_login(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.login_button))
        print("Login Button Validation successful")
        btn.click()

    def is_input_boxes_displayed(self):
        print("validating username and password input box")
        return (self.driver.find_element(*self.username_field).is_displayed() and
                self.driver.find_element(*self.password_field).is_displayed())