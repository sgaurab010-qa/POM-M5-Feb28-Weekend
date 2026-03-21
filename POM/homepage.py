import time

from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from object_repository.homepage_locators import HomePageLocators

loc = HomePageLocators()

class HomePage:

    def __init__(self, driver):
        self.driver = driver        ## self.driver --> driver --> webdriver.Chrome()
        self.ac = ActionChains(driver)
        self.wait = WebDriverWait(driver, 10)

    def click_on_login(self):
        ## self.driver.find_element('link text', 'Log in').click()
        self.driver.find_element(*loc.login_link).click()
        time.sleep(1)

    def validate_logout(self):
        try:
            # self.wait.until(EC.visibility_of_element_located(('xpath', '//a[text()="Log out"]')))
            self.wait.until(EC.visibility_of_element_located(loc.logout))
        except:
            print("Unsuccessfull login")

    def hover(self):
        # comp = self.driver.find_element('xpath', '//a[contains(text(), "Computers")]')
        comp = self.driver.find_element(*loc.computers)
        self.ac.move_to_element(comp).perform()
        time.sleep(1)

    def click_on_desktops(self):
        # self.driver.find_element('xpath', '//a[contains(text(), "Desktops")]').click()
        self.driver.find_element(*loc.desktops).click()
        time.sleep(1)



















