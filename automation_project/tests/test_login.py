import pytest
from pages.login_page import LoginPage


class TestLogin:
    def test_valid_login(self, driver):
        login_page = LoginPage(driver)
        login_page.login("user@example.com", "password123")
        assert login_page.is_login_successful()
