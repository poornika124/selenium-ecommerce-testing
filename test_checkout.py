"""
Test suite: Checkout (End-to-End)
Covers the full purchase flow from adding a product through order confirmation,
plus validation on the customer-information step.
"""

import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.mark.regression
def test_complete_checkout_flow_end_to_end(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.add_product_to_cart_by_name("Sauce Labs Bike Light")
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_driver)
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(logged_in_driver)
    checkout_page.fill_customer_info("Poornika", "M", "603202")

    item_total = checkout_page.get_item_total()
    order_total = checkout_page.get_order_total()
    assert order_total > item_total, "Order total should include tax on top of item total"

    checkout_page.finish_order()
    confirmation = checkout_page.get_confirmation_message()
    assert "thank you" in confirmation.lower()


@pytest.mark.parametrize("first,last,zip_code", [
    ("", "M", "603202"),
    ("Poornika", "", "603202"),
    ("Poornika", "M", ""),
])
def test_checkout_requires_all_customer_fields(logged_in_driver, first, last, zip_code):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_driver)
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(logged_in_driver)
    checkout_page.fill_customer_info(first, last, zip_code)

    error = checkout_page.get_error_message()
    assert "required" in error.lower()
