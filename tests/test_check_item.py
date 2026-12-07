import pytest

from generics.BaseTest import BaseTest
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.add_cart import AddCartPage
from pages.checkout_page import CheckoutPage

class Test_Item_checkout(BaseTest):
    def test_checkout(self, logged_in_page):
        page = logged_in_page
        homepage=HomePage(logged_in_page)
        homepage.verify_home_page_is_displayed()
        addcart=AddCartPage(page)
        addcart.select_item()
        addcart.addcart()
        result1=addcart.verify_cart_item_num()
        assert result1
        addcart.click_cartbutton()
        checkout=CheckoutPage(page)
        checkout.checkoutbtn()
        checkout.firstname()
        checkout.lastname()
        checkout.zipcode()
        checkout.continuebtn()
