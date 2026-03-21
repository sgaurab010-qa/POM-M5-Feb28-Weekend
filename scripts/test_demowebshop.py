from POM.homepage import HomePage
from POM.loginpage import LoginPage
from POM.desktop_page import DesktopPage
from POM.simple_comp_page import SimpleComputerPage
from POM.cartpage import CartPage

from generic_utilities.excel_utility import read_testdata

data = read_testdata()      ## {'invalid_email': 'abcdefg@gmail.com', 'invalid_pwd': 'abcd@12345'}


# def test_unsuccessfull_login(setup):
#     hp = HomePage(setup)
#     lp = LoginPage(setup)
#
#     hp.click_on_login()
#     lp.enter_email(data['invalid_email'])
#     lp.enter_pwd(data['invalid_pwd'])
#     lp.click_on_login_btn()
#     lp.validate_error_msg()


def test_buy_simp_comp(setup):
    hp = HomePage(setup)
    lp = LoginPage(setup)
    dp = DesktopPage(setup)
    sp = SimpleComputerPage(setup)
    cp = CartPage(setup)

    hp.click_on_login()
    lp.enter_email(data['valid_email'])
    lp.enter_pwd(data['valid_pwd'])
    lp.click_on_login_btn()
    hp.validate_logout()
    hp.hover()
    hp.click_on_desktops()
    dp.sort_by(data['sort'])
    dp.view_as(data['viewas'])
    dp.scroll_pagedown()
    dp.click_on_simple_computer()
    sp.select_processor()
    sp.click_on_add_to_cart()
    sp.scroll_to_home()
    sp.click_on_shopping_cart()
    cp.select_country(data['country'])
    cp.enter_postal_code(data['pincode'])
    cp.click_on_terms_service()
    cp.click_on_checkout()




























