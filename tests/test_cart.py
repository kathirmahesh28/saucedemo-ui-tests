def test_added_item_appears_in_cart(products):
    products.add_to_cart("Sauce Labs Backpack")
    cart = products.open_cart()

    assert cart.names() == ["Sauce Labs Backpack"]


def test_removed_item_leaves_cart(products):
    products.add_to_cart("Sauce Labs Backpack")
    products.add_to_cart("Sauce Labs Bike Light")
    cart = products.open_cart()
    cart.remove("Sauce Labs Backpack")

    assert cart.names() == ["Sauce Labs Bike Light"]


def test_cart_count_goes_up_with_each_item(products):
    assert products.cart_count() == 0

    products.add_to_cart("Sauce Labs Backpack")
    assert products.cart_count() == 1

    products.add_to_cart("Sauce Labs Bike Light")
    assert products.cart_count() == 2
