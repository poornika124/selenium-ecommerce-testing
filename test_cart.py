"""
Test suite: Cart
Covers viewing cart contents and removing items.
"""

import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


@pytest.mark.smoke
def test_cart_shows_added_product(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_driver)
    assert cart_page.is_loaded()
    assert "Sauce Labs Backpack" in cart_page.get_cart_item_names()


def test_remove_item_from_cart(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.add_product_to_cart_by_name("Sauce Labs Bike Light")
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_driver)
    assert cart_page.get_cart_item_count() == 2

    cart_page.remove_item(index=0)
    assert cart_page.get_cart_item_count() == 1


def test_empty_cart_has_no_items(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_driver)
    assert cart_page.get_cart_item_count() == 0
