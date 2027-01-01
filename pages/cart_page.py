from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.checkout_page import CheckoutPage


class CartPage:
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    CHECKOUT = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_until_open(self):
        self.wait.until(EC.text_to_be_present_in_element(self.TITLE, "Your Cart"))
        return self

    def names(self):
        elements = self.driver.find_elements(*self.NAMES)
        return [element.text for element in elements]

    def remove(self, product_name):
        button_id = "remove-" + product_name.lower().replace(" ", "-")
        self.driver.find_element(By.ID, button_id).click()

    def checkout(self):
        self.driver.find_element(*self.CHECKOUT).click()
        return CheckoutPage(self.driver)
