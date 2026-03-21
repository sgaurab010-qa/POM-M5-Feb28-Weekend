import time

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from object_repository.loginpage_locators import LoginPageLocators

loc = LoginPageLocators()

class LoginPage:

    def __init__(self, driver):
        self.driver = driver            ## self.driver --> driver --> webdriver.Chrome()
        self.wait = WebDriverWait(driver, 10)

    def enter_email(self, email):
        # self.driver.find_element('id', 'Email').send_keys(email)
        self.driver.find_element(*loc.email_txtbox).send_keys(email)

    def enter_pwd(self, pwd):
        # self.driver.find_element('id', 'Password').send_keys(pwd)
        self.driver.find_element(*loc.pwd_txtbox).send_keys(pwd)

    def click_on_login_btn(self):
        # self.driver.find_element('css selector', 'input[value="Log in"]').click()
        self.driver.find_element(*loc.login_btn).click()
        time.sleep(3)

    def validate_error_msg(self):
        try:
            # self.wait.until(EC.visibility_of_element_located(('xpath', '//span[contains(text(), "Login was unsuccessful")]')))
            self.wait.until(EC.visibility_of_element_located(loc.login_btn))
        except:
            print("Error msg is not validated")

