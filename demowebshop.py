# import time
#
# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
# wait = WebDriverWait(driver, 10)
#
# driver.get('https://demowebshop.tricentis.com/')
# time.sleep(2)
#
# driver.find_element('link text', 'Log in').click()
# time.sleep(1)
# driver.find_element('id', 'Email').send_keys('abcdefgh@gmail.com')
# driver.find_element('id', 'Password').send_keys('abcd@12345')
# driver.find_element('css selector', 'input[value="Log in"]').click()
# time.sleep(2)
#
# try:
#     wait.until(EC.visibility_of_element_located(('xpath', '//span[contains(text(), "Login was unsuccessful")]')))
# except:
#     print("Error msg is not validated")
#
# driver.close()

#################################################################################################################

import time

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)
wait = WebDriverWait(driver, 10)
ac = ActionChains(driver)

driver.get('https://demowebshop.tricentis.com/')
time.sleep(2)

driver.find_element('link text', 'Log in').click()
time.sleep(1)
driver.find_element('id', 'Email').send_keys('steve.jobs123@gmail.com')
driver.find_element('id', 'Password').send_keys('stevejobs')
driver.find_element('css selector', 'input[value="Log in"]').click()
time.sleep(2)

try:
    wait.until(EC.visibility_of_element_located(('xpath', '//a[text()="Log out"]')))
except:
    print("Unsuccessfull login")

comp = driver.find_element('xpath', '//a[contains(text(), "Computers")]')
ac.move_to_element(comp).perform()
time.sleep(1)

driver.find_element('xpath', '//a[contains(text(), "Desktops")]').click()
time.sleep(1)

sort = driver.find_element('xpath', '//select[@id="products-orderby"]')
sort_select = Select(sort)
sort_select.select_by_visible_text("Price: Low to High")
time.sleep(1)

view = driver.find_element('xpath', '//select[@id="products-viewmode"]')
view_select = Select(view)
view_select.select_by_visible_text("List")
time.sleep(1)

ac.send_keys(Keys.PAGE_DOWN).perform()
time.sleep(1)

driver.find_element('xpath', '//a[text()="Simple Computer"]').click()
time.sleep(2)

driver.find_element('css selector', 'input[id="product_attribute_75_5_31_96"]').click()
time.sleep(1)

driver.find_element('css selector', 'input[id="add-to-cart-button-75"]').click()
time.sleep(1)

ac.send_keys(Keys.HOME).perform()
time.sleep(1)

driver.find_element('xpath', '//span[text()="Shopping cart"]').click()
time.sleep(1)

country = driver.find_element('xpath', '//select[@id="CountryId"]')
country_select = Select(country)
country_select.select_by_visible_text("India")
time.sleep(1)

driver.find_element('id', 'ZipPostalCode').send_keys('560044')
time.sleep(1)

driver.find_element('id', 'termsofservice').click()
time.sleep(1)

driver.find_element('id', 'checkout').click()






























































