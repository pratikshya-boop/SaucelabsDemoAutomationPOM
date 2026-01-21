
import time

import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

from data.test_data import test_search_data
from pages.add_to_cart_page import AddToCartPage
from pages.checkout_page import CheckoutPage
from pages.search_page import SearchPage


@allure.title("Perform search, add to cart and checkout")
@pytest.mark.parametrize("user_data", test_search_data)
def test_search_add_checkout(user_data):
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")

    #For headless and jenkins
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    service = Service('/Users/pratikshya/Downloads/chromedriver-mac-arm64/chromedriver')
    driver = webdriver.Chrome(service=service, options=chrome_options)

    driver.get("https://sauce-demo.myshopify.com")

    search = SearchPage(driver)
    cart = AddToCartPage(driver)
    checkout = CheckoutPage(driver)

    search.search_product(user_data["search_keyword"])
    time.sleep(2)
    search.verify_search_successful()

    cart.click_product()
    cart.add_product_to_cart()
    time.sleep(2)

    checkout.checkout()
    checkout.final_checkout()
    time.sleep(5)

    driver.quit()
