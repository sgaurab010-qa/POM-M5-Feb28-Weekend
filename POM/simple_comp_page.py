import time

from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

from object_repository.simpcomppage_locators import SimpCompPageLocators

loc = SimpCompPageLocators()

class SimpleComputerPage:

    def __init__(self, driver):
        self.driver = driver
        self.ac = ActionChains(driver)

    def select_processor(self):
        # self.driver.find_element('css selector', 'input[id="product_attribute_75_5_31_96"]').click()
        self.driver.find_element(*loc.processor).click()
        time.sleep(1)

    def click_on_add_to_cart(self):
        # self.driver.find_element('css selector', 'input[id="add-to-cart-button-75"]').click()
        self.driver.find_element(*loc.cart_btn).click()
        time.sleep(1)

    def scroll_to_home(self):
        self.ac.send_keys(Keys.HOME).perform()
        time.sleep(1)

    def click_on_shopping_cart(self):
        # self.driver.find_element('xpath', '//span[text()="Shopping cart"]').click()
        self.driver.find_element(*loc.shopping_cart).click()
        time.sleep(1)
