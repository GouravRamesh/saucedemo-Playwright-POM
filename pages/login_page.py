from playwright.sync_api._generated import Page


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.__username="#user-name"
        self.__password="#password"
        self.__loginbtn="#login-button"
        self.__errmsg="//h3[contains(text(),'Username and password do not match')]"


    def set_username(self,un):
        self.page.locator(self.__username).fill(un)

    def set_password(self,pw):
        self.page.locator(self.__password).fill(pw)

    def click_loginbtn(self):
        self.page.locator(self.__loginbtn).click()

    def verify_err_msg(self):
        try:
            self.page.locator(self.__errmsg).wait_for()
            print("Error message is displayed")
            return True
        except:
            print("Error message is not displayed")
            return False



