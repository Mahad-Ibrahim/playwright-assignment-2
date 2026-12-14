# Saucedemo tests (Python)

UI tests for https://www.saucedemo.com, written with pytest and Playwright's sync API. Each page of the site gets its own page object class, and the tests only call methods on those classes.

## Layout

Everything is in the project root.

- `conftest.py` has the `browser_page` fixture. It starts Chromium, opens a page and closes the browser when the test ends.
- `login.py` has `Login`, which opens the site and logs in. It also loads `testdata.json`, and the checkout test imports the data from here.
- `products.py` has `Products`: add to cart, read the cart badge, open the cart.
- `cart.py` has `Cart`, which reads the item names and starts checkout.
- `checkout.py` has `Checkout`. One class covers both checkout steps (your information, then the overview).
- `order_complete.py` has `OrderComplete` for the thank-you page.
- `locators.py` holds the accessible names passed to `get_by_role()`, plus a few CSS and XPath selectors.
- `testdata.json` holds the site URL, login and checkout details, the three products, and the text the tests expect to see.

## Tests

`test_login.py` has two tests. `test_login_with_valid_user` logs in as `standard_user` and checks that the Products page loads. `test_login_with_wrong_password` uses a wrong password and checks the error message.

`test_checkout.py` has one test, `test_buy_three_products`. It adds three products, checks the cart count and the item names, fills in the checkout form, checks the payment info on the overview, finishes the order and checks the thank-you message.

## Setup

```
python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
```

## Running

Run pytest from the project folder:

```
pytest -v
```

The browser opens in a normal window because `conftest.py` launches it with `headless=False`. On a machine with no display, like a CI runner or a server, run it under Xvfb:

```
xvfb-run pytest -v
```

The tests save `login_success.png`, `login_failed.png` and `order_complete.png` into `screenshots/`. Playwright creates the folder on the first run, and `.gitignore` already excludes it.

## Notes

Locators go through `get_by_role()` with an accessible name wherever the element has one. CSS or XPath is only there for elements with no usable role, like the page title, product cards, the cart badge, cart rows and the payment info line. The cart icon also uses CSS (`.shopping_cart_link`), even though the live site gives it a button role, so it could move to `get_by_role()`.

If the site changes its wording, the expected text (error message, page title, thank-you message, card) is in `testdata.json`.

`requirements.txt` doesn't pin versions. All three tests passed against the live site on 14 December 2026 with Playwright 1.66.0 and its Chromium 160 build.
