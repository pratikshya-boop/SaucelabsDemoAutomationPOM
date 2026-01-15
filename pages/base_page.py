from logging import exception

import allure
from click import argument
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)



    @allure.step("Click on element with xpath: {xpath}")
    def click_element(self, xpath):
            element = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            element.click()
    @allure.step("Send keys '{keys} to element with xpath: {xpath}")
    def send_keys(self, xpath, keys):
        element = self.wait.until(EC.visibility_of_element_located((By.XPATH, xpath)))
        element.clear()
        element.send_keys(keys)

    @allure.step("Verify text in URL: {text}")
    def verify_text_in_url(self, text):
        assert text in self.driver.current_url, f"'{text}' not found in URL"


