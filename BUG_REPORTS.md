# Bug reports

I found these bugs by testing [Sauce Demo](https://www.saucedemo.com) by hand with its `problem_user` account. Sauce Demo is a practice site, and this account is broken on purpose.

Each bug was checked against `standard_user`, where the same steps work correctly.

**Environment:** Chrome 159, macOS 13.5, tested January 2027

| ID | Summary | Severity |
|---|---|---|
| BUG-1 | All products show the same wrong image | Medium |
| BUG-2 | Sorting products does nothing | Medium |
| BUG-3 | Checkout is blocked because Last Name can't be filled in | High |

## BUG-1: All products show the same wrong image

**Severity:** Medium. Shoppers can't see what they are buying, but names, prices and descriptions are still shown.

**Steps**

1. Log in as `problem_user`.
2. Look at the product images on the Products page.

**Expected:** each product shows its own photo.

**Actual:** all 6 products show the same unrelated picture.

**Notes:** the image file's name starts with `sl-404`, which suggests a "not found" placeholder.

![Products page where every product has the same picture](bug_screenshots/bug-1-wrong-images.png)

## BUG-2: Sorting products does nothing

**Severity:** Medium. Products are harder to compare, but shoppers can still browse them.

**Steps**

1. Log in as `problem_user`.
2. Choose "Price (low to high)" in the sort menu.

**Expected:** products are reordered, starting with the cheapest ($7.99).

**Actual:** the order does not change, and the menu goes back to "Name (A to Z)".

**Notes:** "Name (Z to A)" and "Price (high to low)" fail the same way.

![Products page after sorting by price, still in name order](bug_screenshots/bug-2-sorting.png)

## BUG-3: Checkout is blocked because Last Name can't be filled in

**Severity:** High. The order can't be completed, and I found no way around it.

**Steps**

1. Log in as `problem_user`.
2. Add "Sauce Labs Backpack" to the cart, open the cart and click Checkout.
3. Type "Test" in First Name.
4. Type "User" in Last Name.
5. Type "3000" in Zip/Postal Code and click Continue.

**Expected:** Last Name shows "User", and the order overview opens.

**Actual:** Last Name stays empty and First Name changes to "r". Continue shows "Error: Last Name is required".

**Notes:** text typed in Last Name goes into First Name. Each letter replaces the one before, so only the last letter is left.

![Checkout form with an empty Last Name box and an error message](bug_screenshots/bug-3-checkout.png)
