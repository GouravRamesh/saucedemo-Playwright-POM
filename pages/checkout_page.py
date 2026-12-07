from playwright.sync_api import expect
from playwright.sync_api._generated import Page


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.__checkoutbtn = "//button[contains(text(),'Checkout')]"
        self.__firstname = "#first-name"
        self.__lastname = "#last-name"
        self.__zipcode = "#postal-code"
        self.__continuebtn = "#continue"
        self.__finish = "#finish"
        self.__order_item = '[data-test="inventory-item-name"]'
        self.__order_confirmation = '[data-test="complete-header"]'

    def checkoutbtn(self):
        self.page.locator(self.__checkoutbtn).click()

    def firstname(self):
        self.page.locator(self.__firstname).fill("sauce")

    def lastname(self):
        self.page.locator(self.__lastname).fill("user")

    def zipcode(self):
        self.page.locator(self.__zipcode).fill("76172")

    def continuebtn(self):
        self.page.locator(self.__continuebtn).click()

    def verify_backpack_in_order_summary(self):
        expect(self.page.locator(self.__order_item)).to_contain_text("Sauce Labs Backpack")

    def finish_checkout(self):
        self.page.locator(self.__finish).click()

    def verify_order_confirmation(self):
        expect(self.page.locator(self.__order_confirmation)).to_have_text(
            "Thank you for your order!"
        )
