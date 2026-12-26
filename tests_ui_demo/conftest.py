import allure
import pytest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils import attach


class AuthData:
    base_url = "https://www.saucedemo.com/"
    accepted_user = "standard_user"
    accepted_password = "secret_sauce"
    sauce_lab_text = "Sauce Labs Backpack"
    cart_cont = "$29.99"


@pytest.fixture(scope='function')
def driver():
    options = Options()
    options.add_argument("--window-size=1920,1080")

    selenoid_capabilities = {
        "browserName": "chrome",
        "selenoid:options": {
            "enableVNC": True,
            "enableVideo": True
        }
    }

    options.capabilities.update(selenoid_capabilities)

    browser = webdriver.Remote(
        command_executor="https://user1:1234@selenoid.qa.guru/wd/hub",
        options=options
    )

    yield browser

    try:
        with allure.step('Собираем информацию и закрываем браузер'):
            attach.add_screenshot(browser)
            attach.add_page_source(browser)
            attach.add_console_logs(browser)
            attach.add_video(browser)

    finally:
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