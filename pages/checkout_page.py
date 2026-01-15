import allure
from pages.base_page import BasePage
from utils.screenshot import take_screenshot

class CheckoutPage(BasePage):

    CHECKOUT_BUTTON = "//a[normalize-space()='Check Out']"
    FINAL_CHECKOUT = "//input[@id='checkout']"
    @allure.step("Proceed to checkout")
    def checkout(self):
        try:
            self.click_element(self.CHECKOUT_BUTTON)
        except Exception as e:
            take_screenshot(self.driver, "Checkout_failed")
            raise e
    def final_checkout(self):
        try:
            self.click_element(self.FINAL_CHECKOUT)
        except Exception as e:
            take_screenshot(self.driver, "Final_checkout_failed")