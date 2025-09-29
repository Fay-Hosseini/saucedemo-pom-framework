from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")        # Products
    FIRST_ADD_TO_CART_BTN=(By.XPATH, "(//button[text()='Add to cart'])[1]")
    CART_ICON = (By.XPATH, "//a[@class='shopping_cart_link']")

    def get_title(self):
        return self.get_text(self.TITLE)

    def add_first_item_to_cart(self):
        self.click(self.FIRST_ADD_TO_CART_BTN)

    def go_to_cart(self):
        self.click(self.CART_ICON)