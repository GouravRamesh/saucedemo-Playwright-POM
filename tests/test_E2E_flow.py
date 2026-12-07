from generics.BaseTest import BaseTest
from pages.add_cart import AddCartPage
from pages.checkout_page import CheckoutPage
from pages.home_page import HomePage


class TestE2EFlow(BaseTest):
    def test_complete_purchase(self, logged_in_page):
        page = logged_in_page
        home_page = HomePage(page)
        assert home_page.verify_home_page_is_displayed()

        cart_page = AddCartPage(page)
        cart_page.select_item()
        cart_page.addcart()
        assert cart_page.verify_cart_item_num()
        cart_page.click_cartbutton()

        checkout_page = CheckoutPage(page)
        checkout_page.checkoutbtn()
        checkout_page.firstname()
        checkout_page.lastname()
        checkout_page.zipcode()
        checkout_page.continuebtn()
        checkout_page.verify_backpack_in_order_summary()
        checkout_page.finish_checkout()
        checkout_page.verify_order_confirmation()

        home_page.click_left_nav_btn()
        home_page.click_logout_btn()
