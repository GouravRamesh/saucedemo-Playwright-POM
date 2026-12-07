from pages.login_page import LoginPage
from pages.home_page import HomePage
from generics.BaseTest import BaseTest
import pytest

class Test_home_page(BaseTest):

    def test_home_page(self, logged_in_page):
        home_page=HomePage(logged_in_page)
        home_page.verify_home_page_is_displayed()
        home_page.click_left_nav_btn()
        home_page.click_logout_btn()
        


