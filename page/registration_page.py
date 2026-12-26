import pytest
import allure
from tests_ui_demo.login_page_locators import LoginPageLocators
from tests_ui_demo.conftest import BasePage, AuthData

class RegistrationPage:

    def __init__(self):
        self.page_auth = None

    @allure.step('Заходим на страницу')
    def open_login_page(self, driver):
        self.page_auth = BasePage(driver)
        self.page_auth.open(AuthData.base_url)
        return self.page_auth

    @allure.step('Вынесенный метод авторизации')
    def test_registration_page(self, driver):
        user_field = self.page_auth.find_element(LoginPageLocators.ID_USERNAME)
        user_field.send_keys(AuthData.accepted_user)

        password_field = self.page_auth.find_element(LoginPageLocators.ID_PASSWORD)
        password_field.send_keys(AuthData.accepted_password)

        button_field = self.page_auth.find_element(LoginPageLocators.LOGIN_BUTTON)
        button_field.click()