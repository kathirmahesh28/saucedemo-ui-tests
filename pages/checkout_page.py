from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CheckoutPage:
    """Covers all three checkout steps: your details, the order overview and the confirmation."""

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTCODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    ITEM_TOTAL = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
    CONFIRMATION = (By.CSS_SELECTOR, "[data-test='complete-header']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def enter_details(self, first_name, last_name, postcode):
        self.wait.until(EC.visibility_of_element_located(self.FIRST_NAME)).send_keys(first_name)
        self.driver.find_element(*self.LAST_NAME).send_keys(last_name)
        self.driver.find_element(*self.POSTCODE).send_keys(postcode)
        self.driver.find_element(*self.CONTINUE).click()

    def error_message(self):
        return self.wait.until(EC.visibility_of_element_located(self.ERROR)).text

    def item_total(self):
        # The label reads like "Item total: $39.98".
        label = self.wait.until(EC.visibility_of_element_located(self.ITEM_TOTAL)).text
        return float(label.split("$")[1])

    def finish(self):
        self.wait.until(EC.element_to_be_clickable(self.FINISH)).click()

    def confirmation(self):
        return self.wait.until(EC.visibility_of_element_located(self.CONFIRMATION)).text
