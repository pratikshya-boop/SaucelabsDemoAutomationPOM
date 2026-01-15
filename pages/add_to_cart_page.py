import allure
from pages.base_page import BasePage
from utils.screenshot import take_screenshot

class AddToCartPage(BasePage):

    # Example XPATH for first product; update according to your site
    PRODUCT = "//a[contains(@id,'product-1')]"
    ADD_TO_CART_BUTTON = "//input[@id='add']"

    @allure.step("Click on product")
    def click_product(self):
        try:
            self.click_element(self.PRODUCT)  # BasePage.click handles element
        except Exception as e:
            take_screenshot(self.driver, "Click_product_failed")
            raise e

    @allure.step("Add product to cart")
    def add_product_to_cart(self):
        try:
            self.click_element(self.ADD_TO_CART_BUTTON)  # Then click Add to Cart
        except Exception as e:
            take_screenshot(self.driver, "Add_to_cart_failed")
            raise e
