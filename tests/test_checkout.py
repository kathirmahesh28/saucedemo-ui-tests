def test_full_purchase_shows_confirmation(products):
    products.add_to_cart("Sauce Labs Backpack")
    products.add_to_cart("Sauce Labs Bike Light")
    checkout = products.open_cart().checkout()
    checkout.enter_details("Test", "User", "3000")

    assert checkout.item_total() == 39.98  # 29.99 + 9.99

    checkout.finish()

    assert checkout.confirmation() == "Thank you for your order!"
    assert products.cart_count() == 0


def test_missing_postcode_shows_error(products):
    products.add_to_cart("Sauce Labs Backpack")
    checkout = products.open_cart().checkout()
    checkout.enter_details("Test", "User", "")

    assert checkout.error_message() == "Error: Postal Code is required"
