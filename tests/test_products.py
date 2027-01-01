def test_sort_by_price_low_to_high(products):
    products.sort_by("Price (low to high)")
    prices = products.prices()

    assert len(prices) == 6
    assert prices == sorted(prices)


def test_sort_by_name_a_to_z(products):
    # The page starts in A to Z order, so reverse it first to prove the sort works.
    products.sort_by("Name (Z to A)")
    products.sort_by("Name (A to Z)")
    names = products.names()

    assert len(names) == 6
    assert names == sorted(names)
