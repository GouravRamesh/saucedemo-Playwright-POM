from playwright.sync_api._generated import Page

class HomePage:
    def __init__(self,page:Page):
        self.page = page
        self.__homepae=".app_logo"
        self.__leftnavbtn="#react-burger-menu-btn"
        self.__logoutbtn="#logout_sidebar_link"
        self.page=page


    def verify_home_page_is_displayed(self):
        try:
            self.page.locator(self.__homepae).wait_for()
            print("Home page is displayed")
            return True
        except:
            print("Home page is not displayed")
            return False


    def click_left_nav_btn(self):
        self.page.locator(self.__leftnavbtn).click()

    def click_logout_btn(self):
        self.page.locator(self.__logoutbtn).click()