"""
Test suite: Login
Covers valid login, invalid credentials, locked-out user, and empty-field validation.
"""

import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.config import VALID_USER, INVALID_USER, LOCKED_OUT_USER


@pytest.mark.smoke
def test_valid_login_shows_inventory_page(driver):
    login_page = LoginPage(driver).load()
    login_page.login(VALID_USER["username"], VALID_USER["password"])

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded(), "Expected to land on the Products page after login"


def test_invalid_credentials_show_error(driver):
    login_page = LoginPage(driver).load()
    login_page.login(INVALID_USER["username"], INVALID_USER["password"])

    error = login_page.get_error_message()
    assert "do not match" in error.lower() or "not match" in error.lower()


def test_locked_out_user_is_blocked(driver):
    login_page = LoginPage(driver).load()
    login_page.login(LOCKED_OUT_USER["username"], LOCKED_OUT_USER["password"])

    error = login_page.get_error_message()
    assert "locked out" in error.lower()


@pytest.mark.parametrize("username,password", [
    ("", ""),
    ("standard_user", ""),
    ("", "secret_sauce"),
])
def test_empty_fields_show_validation_error(driver, username, password):
    login_page = LoginPage(driver).load()
    login_page.login(username, password)

    error = login_page.get_error_message()
    assert "required" in error.lower()
