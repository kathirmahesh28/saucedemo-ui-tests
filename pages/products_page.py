from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from pages.cart_page import CartPage


class ProductsPage:
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    SORT_MENU = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def title(self):
        return self.wait.until(EC.visibility_of_element_located(self.TITLE)).text

    def sort_by(self, option_text):
        menu = self.driver.find_element(*self.SORT_MENU)
        Select(menu).select_by_visible_text(option_text)

    def prices(self):
        elements = self.driver.find_elements(*self.PRICES)
        return [float(element.text.replace("$", "")) for element in elements]

    def names(self):
        elements = self.driver.find_elements(*self.NAMES)
        return [element.text for element in elements]

    def add_to_cart(self, product_name):
        button_id = "add-to-cart-" + product_name.lower().replace(" ", "-")
        self.driver.find_element(By.ID, button_id).click()

    def cart_count(self):
        # The badge is not on the page at all when the cart is empty.
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def open_cart(self):
        self.driver.find_element(*self.CART_LINK).click()
        return CartPage(self.driver).wait_until_open()
