from playwright.sync_api._generated import Page


class AddCartPage:
    def __init__(self,page:Page):
        self.page=page
        self.__select_item="//div[contains(text(),'Backpack')]"
        self.__addcartbtn="#add-to-cart"
        self.__cartnum="//span[contains(text(),'1')]"
        self.__remove="//button[contains(text(),'Remove')]"



    def select_item(self):
        self.page.locator(self.__select_item).click()

    def addcart(self):
        self.page.locator(self.__addcartbtn).click()

    def verify_cart_item_num(self):
        try:
            self.page.locator(self.__cartnum).wait_for()
            print("Added 1 Item in cart")
            return True
        except:
            print("Failed to add 1 Item in cart")
            return False

    def click_cartbutton(self):
        self.page.locator(self.__cartnum).click()

    def verify_added_item_remove(self):
        try:
            self.page.locator(self.__remove).click()
            print("Removed 1 Item in cart")
            return True
        except:
            print("Failed to remove 1 Item in cart")
            return False

