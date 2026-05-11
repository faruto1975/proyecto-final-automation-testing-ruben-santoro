from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):

    ADD_TO_CART = (By.ID, "add-to-cart-sauce-labs-backpack")
    SHOPPING_CART = (By.CLASS_NAME, "shopping_cart_link")

    def add_product(self):
        self.click(self.ADD_TO_CART)

    def open_cart(self):
        self.click(self.SHOPPING_CART)