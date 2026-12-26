
import os
import pytest

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AuthData:
    base_url = "https://www.saucedemo.com/"
    accepted_user = "standard_user"
    accepted_password = "secret_sauce"
    sauce_lab_text = "Sauce Labs Backpack"
    cart_cont = "$29.99"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")

    selenoid_url = os.getenv("SELENOID_URL")

    if selenoid_url:
        browser = webdriver.Remote(
            command_executor=selenoid_url,
            options=options
        )
    else:
        browser = webdriver.Chrome(options=options)

    yield browser

    browser.quit()


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, url):
        self.driver.get(url)

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def with_page_load(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )
