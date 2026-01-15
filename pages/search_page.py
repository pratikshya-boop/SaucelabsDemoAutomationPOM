import allure
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from utils.screenshot import take_screenshot

class SearchPage(BasePage):

    SEARCH_FIELD = "//input[@id='search-field']"
    SEARCH_RESULTS = "//a[contains(@id,'product-')]"

    @allure.step("Search product: {product_name}")
    def search_product(self, product_name):
        try:
            self.send_keys(self.SEARCH_FIELD, product_name)
        except Exception as e:
            take_screenshot(self.driver, "Search_product_failed")
            raise e

    @allure.step("Verify search results are displayed")
    def verify_search_successful(self):
        try:
            results = self.wait.until(
                EC.presence_of_all_elements_located((By.XPATH, self.SEARCH_RESULTS))
            )
            assert len(results) > 0, "No search results found"
        except AssertionError as e:
            take_screenshot(self.driver, "Verify_search_failed")
            raise e


