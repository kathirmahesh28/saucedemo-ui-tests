# Sauce Demo UI Tests

[![UI tests](https://github.com/kathirmahesh28/saucedemo-ui-tests/actions/workflows/tests.yml/badge.svg)](https://github.com/kathirmahesh28/saucedemo-ui-tests/actions/workflows/tests.yml)

Automated browser tests for [Sauce Demo](https://www.saucedemo.com), a practice shopping site, written in Python with Selenium and pytest. They run on every push with GitHub Actions.

The project also includes [three bug reports](BUG_REPORTS.md) from testing the site by hand.

## What is tested

| Area | Tests |
|---|---|
| Login | Valid login, locked-out user, wrong password |
| Products | Sort by price (low to high), sort by name (A to Z) |
| Cart | Add an item, remove an item, cart count |
| Checkout | Full purchase with a price check, missing postcode error |

## Run the tests

You need Python 3.12 and Google Chrome.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -m pytest -v
```

Chrome runs hidden by default. To watch the tests:

```bash
HEADED=1 .venv/bin/python -m pytest -v
```

If a test fails, a screenshot is saved in `screenshots/`. On GitHub, you can download it from the failed run.

## How it is organised

- `pages/` has one class per page. Each class knows where things are on that page and how to use them, so a change to the site is fixed in one place. This is the page object pattern.
- `tests/` has the tests, which read like the steps a shopper takes.
- `tests/conftest.py` gives every test a clean browser and saves the screenshots.

## Choices worth explaining

- **Sorting by name starts in reverse.** The page is already in A to Z order, so a simple test would pass even if sorting was broken. The test sorts Z to A first.
- **Removing an item starts with two in the cart.** With one, the test could not tell "removed the right item" from "emptied the cart".
- **No fixed pauses.** The tests wait for something specific to appear, which makes them quicker and more reliable.

## Limitations

- The tests use a live site, so they fail if Sauce Demo is down or changes.
- They only run in Chrome.
- Tax, the final total and the missing name errors are not tested.
