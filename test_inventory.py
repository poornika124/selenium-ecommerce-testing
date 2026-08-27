"""
Test suite: Inventory (Product Listing)
Covers product sorting and adding items to the cart.
"""

import pytest
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_add_single_product_to_cart(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")

    assert inventory_page.get_cart_count() == 1


def test_add_multiple_products_to_cart(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.add_product_to_cart_by_name("Sauce Labs Bike Light")
    inventory_page.add_product_to_cart_by_name("Sauce Labs Bolt T-Shirt")

    assert inventory_page.get_cart_count() == 3


@pytest.mark.parametrize("sort_option", ["lohi", "hilo"])
def test_sort_products_by_price(logged_in_driver, sort_option):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.sort_products(sort_option)

    prices = inventory_page.get_product_prices()
    expected = sorted(prices) if sort_option == "lohi" else sorted(prices, reverse=True)
    assert prices == expected


def test_sort_products_alphabetically(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.sort_products("az")

    names = inventory_page.get_product_names()
    assert names == sorted(names)
