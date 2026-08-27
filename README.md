# E-commerce Website Test Automation using Selenium

An automated regression test suite built with **Selenium WebDriver**, **PyTest**, and the
**Page Object Model (POM)** design pattern. It validates the core shopping flow — login,
product listing/sorting, cart, and checkout — on [SauceDemo](https://www.saucedemo.com/),
a public e-commerce site built for practicing test automation.

## Problem Statement
Manual regression testing of web application workflows (login, search, cart, checkout)
is time-consuming and error-prone across releases.

## Solution
This suite automates the critical shopping journey end-to-end and runs on every push via
GitHub Actions, so regressions are caught automatically instead of relying on manual re-testing.

## Tech Stack
- **Selenium WebDriver** — browser automation
- **PyTest** — test runner, fixtures, parametrization
- **Page Object Model** — one class per page, keeping locators/actions separate from test logic
- **pytest-html** — HTML test reports
- **GitHub Actions** — CI pipeline (headless Chrome on every push/PR)

## Project Structure
```
selenium-ecommerce-testing/
├── pages/                  # Page Object classes
│   ├── base_page.py        # Shared wait/click/type helpers
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/                  # Test cases
│   ├── conftest.py         # Fixtures: driver setup/teardown, login helper, screenshot-on-fail
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   └── test_checkout.py
├── utils/
│   └── config.py           # Base URL, test credentials
├── reports/                 # Generated HTML reports & failure screenshots (gitignored)
├── .github/workflows/
│   └── tests.yml            # CI pipeline
├── pytest.ini
└── requirements.txt
```

## Setup

```bash
git clone https://github.com/poornika2005/selenium-ecommerce-testing.git
cd selenium-ecommerce-testing
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

You'll also need a matching browser driver on your PATH (or use `webdriver-manager`,
already included in `requirements.txt`, which downloads the right driver automatically).

## Running the Tests

```bash
# Run the full suite (Chrome, visible browser)
pytest

# Run headless (e.g. for CI or no display)
pytest --headless

# Run against Firefox instead
pytest --browser=firefox

# Run only smoke tests
pytest -m smoke

# Run only the end-to-end regression checkout flow
pytest -m regression

# Generate an HTML report
pytest --html=reports/report.html
```

## What's Covered
| Area | Scenarios |
|---|---|
| Login | valid login, invalid credentials, locked-out user, empty-field validation |
| Inventory | add single/multiple items to cart, sort by price (low↔high), sort alphabetically |
| Cart | view added items, remove items, empty-cart state |
| Checkout | full end-to-end purchase flow, order total vs. item total (tax) check, required-field validation |

## Design Notes
- **Page Object Model** keeps element locators in one place per page — if the UI changes,
  only the relevant page class needs updating, not every test.
- **Fixtures** (`conftest.py`) handle browser setup/teardown and a reusable `logged_in_driver`
  fixture so tests don't repeat login steps.
- **Failure screenshots** are saved automatically to `reports/screenshots/` when a test fails,
  making CI failures easier to debug without re-running locally.
- **Parametrized tests** cover multiple input combinations (e.g. empty-field variants) without
  duplicating test code.

## Conclusion
Reduced manual regression testing effort and improved defect detection through repeatable,
automated test execution across the core purchase flow.
