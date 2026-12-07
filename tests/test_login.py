import os

from generics.BaseTest import BaseTest
from pages.login_page import LoginPage
from pages.home_page import HomePage


class Test_valid_login(BaseTest):
    def test_valid_login(self):
        login_page=LoginPage(self.page)
        login_page.set_username(os.getenv("UI_USERNAME"))
        login_page.set_password(os.getenv("UI_PASSWORD"))
        login_page.click_loginbtn()

        home_page=HomePage(self.page)
        home_page.verify_home_page_is_displayed()
        home_page.click_left_nav_btn()
        home_page.click_logout_btn()

    def test_invalid_login(self):
        login_page=LoginPage(self.page)
        login_page.set_username(os.getenv("invalid_username"))
        login_page.set_password(os.getenv("invalid_password"))
        login_page.click_loginbtn()
        login_page.verify_err_msg()



