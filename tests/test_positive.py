import time

from selenium.webdriver.support.wait import WebDriverWait

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

# Login with valid credentials
def test_valid_login(driver):
    login_page = LoginPage(driver)   # create a LoginPage object with the driver
    login_page.load()
    login_page.login("standard_user", "secret_sauce")
    assert "inventory.html" in driver.current_url

# Add product to cart and checkout
def test_add_to_cart_and_checkout(driver):
    login = LoginPage(driver)
    login.load()
    login.login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)
    assert inventory.get_title() == "Products"

    inventory.add_first_item_to_cart()
    inventory.go_to_cart()

    cart = CartPage(driver)
    item_name = cart.get_item_name()
    assert item_name != ""
    cart.proceed_to_checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_checkout_info("John", "Doe", "12345")
    checkout.finish_order()
    assert checkout.get_confirmation() == "Thank you for your order!"

def test_performance_glitch_user_login(driver):
    login_page = LoginPage(driver)   # create a LoginPage object with the driver
    login_page.load()
    login_page.login("performance_glitch_user", "secret_sauce")
    assert "inventory.html" in driver.current_url

def test_problem_user_purchase(driver):
    login_page = LoginPage(driver)   # create a LoginPage object with the driver
    login_page.load()
    login_page.login("problem_user", "secret_sauce")
    assert "inventory.html" in driver.current_url

def test_product_detail_navigation(driver):
    login = LoginPage(driver)
    login.load()
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.click_first_inventory_item()
    assert "inventory-item.html" in driver.current_url
    inventory.click_back_to_products()
    assert "inventory.html" in driver.current_url

def test_add_multiple_and_remove_one(driver):
    login = LoginPage(driver)
    login.load()
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_first_item_to_cart()
    time.sleep(2)
    inventory.add_second_item_to_cart()
    time.sleep(2)
    # Remove the 1st item
    inventory.remove_first_item_to_cart()

    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.cart_quantity()
   # print("The number of items: ",cart.cart_quantity())
    assert cart.cart_quantity() == 1

