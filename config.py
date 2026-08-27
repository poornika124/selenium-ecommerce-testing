"""
Central configuration for the test suite.
Keeping these values in one place makes it easy to point the suite
at a different environment or credential set without touching test code.
"""

BASE_URL = "https://www.saucedemo.com/"

# SauceDemo's published demo accounts (public test data, not real credentials)
VALID_USER = {"username": "standard_user", "password": "secret_sauce"}
LOCKED_OUT_USER = {"username": "locked_out_user", "password": "secret_sauce"}
PROBLEM_USER = {"username": "problem_user", "password": "secret_sauce"}

INVALID_USER = {"username": "invalid_user", "password": "wrong_password"}

DEFAULT_BROWSER = "chrome"
IMPLICIT_WAIT_SECONDS = 5
