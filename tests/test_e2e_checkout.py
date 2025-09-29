from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

def test_e2e_checkout(driver):
    # Step 1: Login
    login = LoginPage(driver)
    login.load()
    login.login("standard_user", "secret_sauce")



    assert "Swag Labs" in driver.title
    assert login.get_text(("xpath", "//div[@class='app_logo']")) == "Swag Labs"

    # Step 2: Verify on inventory page
    inventory = InventoryPage(driver)
    assert inventory.get_title() == "Products"

    # Step 3: Add item and go to cart
    inventory.add_first_item_to_cart()
    inventory.go_to_cart()

    # Step 4: Verify item in cart
    cart = CartPage(driver)
    item_name = cart.get_item_name()
    assert item_name != ""
    cart.proceed_to_checkout()

    # Step 5: Checkout and confirm
    checkout = CheckoutPage(driver)
    checkout.fill_checkout_info("John", "Doe", "12345")
    checkout.finish_order()
    assert checkout.get_confirmation() == "Thank you for your order!"
