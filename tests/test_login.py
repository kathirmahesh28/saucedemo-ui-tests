from pages.login_page import LoginPage
from pages.products_page import ProductsPage

# Public test password, shown on the Sauce Demo login page.
PASSWORD = "secret_sauce"


def test_valid_login_opens_products_page(driver):
    LoginPage(driver).open().login("standard_user", PASSWORD)

    assert ProductsPage(driver).title() == "Products"


def test_locked_out_user_sees_error(driver):
    page = LoginPage(driver).open()
    page.login("locked_out_user", PASSWORD)

    assert "this user has been locked out" in page.error_message()


def test_wrong_password_sees_error(driver):
    page = LoginPage(driver).open()
    page.login("standard_user", "wrong_password")

    assert "Username and password do not match" in page.error_message()
