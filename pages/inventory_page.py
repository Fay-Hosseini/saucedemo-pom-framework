from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")        # Products
    FIRST_ADD_TO_CART_BTN=(By.XPATH, "(//button[text()='Add to cart'])[1]")
    SECOND_ADD_TO_CART_BTN=(By.XPATH, "(//button[text()='Add to cart'])[2]")
    FIRST_REMOVE_TO_CART_BTN = (By.ID, "remove-sauce-labs-backpack")
    CART_ICON = (By.XPATH, "//a[@class='shopping_cart_link']")
    FIRST_INVENTORY_ITEM_NAME = (By.XPATH, "//a[@id='item_4_title_link']")
    BACK_TO_PRODUCTS = (By.ID, "back-to-products")

    def get_title(self):
        return self.get_text(self.TITLE)

    def add_first_item_to_cart(self):
        self.click(self.FIRST_ADD_TO_CART_BTN)

    def add_second_item_to_cart(self):
        self.click(self.SECOND_ADD_TO_CART_BTN)

    def remove_first_item_to_cart(self):
        self.click(self.FIRST_REMOVE_TO_CART_BTN)

    def go_to_cart(self):
        self.click(self.CART_ICON)

    def click_first_inventory_item(self):
        self.click(self.FIRST_INVENTORY_ITEM_NAME)

    def click_back_to_products(self):
        self.click(self.BACK_TO_PRODUCTS)
