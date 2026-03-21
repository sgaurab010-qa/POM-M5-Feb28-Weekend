import time

from selenium.webdriver.support.select import Select
from object_repository.cartpage_locators import CartPageLocators

loc = CartPageLocators()

class CartPage:

    def __init__(self, driver):
        self.driver = driver

    def select_country(self, text):
        # country = self.driver.find_element('xpath', '//select[@id="CountryId"]')
        country = self.driver.find_element(*loc.country_id)
        country_select = Select(country)
        country_select.select_by_visible_text(text)
        time.sleep(1)

    def enter_postal_code(self, code):
        # self.driver.find_element('id', 'ZipPostalCode').send_keys(code)
        self.driver.find_element(*loc.postal_code).send_keys(code)
        time.sleep(1)

    def click_on_terms_service(self):
        # self.driver.find_element('id', 'termsofservice').click()
        self.driver.find_element(*loc.terms_service).click()
        time.sleep(1)

    def click_on_checkout(self):
        # self.driver.find_element('id', 'checkout').click()
        self.driver.find_element(*loc.checkout_btn).click()