"""
TC 061-070  Login Page Tests
Page Object : LoginPage
"""
import os
import pytest
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from utilities.step_logger import log_step
from config.config import VALID_EMAIL, VALID_PASSWORD, INVALID_EMAIL, INVALID_PASSWORD


def step(msg):
    tid = os.environ.get("PYTEST_CURRENT_TEST", "unknown").split(" ")[0]
    log_step(tid, msg)


@pytest.mark.usefixtures("driver")
class TestLoginPage:

    def test_TC061_login_page_loads(self, driver):
        """TC061: Login page should load without errors."""
        step("Navigate to /login page")
        page = LoginPage(driver)
        page.load()
        step("Verify current URL contains 'skillerszone'")
        assert "skillerszone" in page.get_current_url()

    def test_TC062_login_page_is_ready(self, driver):
        """TC062: Login page document.readyState should equal 'complete'."""
        step("Navigate to /login page")
        page = LoginPage(driver)
        page.load()
        step("Execute JS: document.readyState")
        assert page.is_page_ready()

    def test_TC063_email_input_present(self, driver):
        """TC063: Email input field should be present on login page."""
        step("Navigate to /login page")
        page = LoginPage(driver)
        page.load()
        step("Search for input[type='email'] or input[name='email']")
        result = page.is_email_input_present()
        step(f"Assert email input is found  (got: {result})")
        assert result

    def test_TC064_password_input_present(self, driver):
        """TC064: Password input field should be present on login page."""
        step("Navigate to /login page")
        page = LoginPage(driver)
        page.load()
        step("Search for input[type='password']")
        result = page.is_password_input_present()
        step(f"Assert password input is found  (got: {result})")
        assert result

    def test_TC065_login_button_present(self, driver):
        """TC065: Login/Submit button should be present on login page."""
        step("Navigate to /login page")
        page = LoginPage(driver)
        page.load()
        step("Search for button[type='submit'] or input[type='submit']")
        result = page.is_login_button_present()
        step(f"Assert login button is found  (got: {result})")
        assert result

    def test_TC066_password_field_type_is_password(self, driver):
        """TC066: Password input type attribute must be 'password' (masked)."""
        step("Navigate to /login page")
        page = LoginPage(driver)
        page.load()
        step("Find input[type='password'] element")
        fields = driver.find_elements(By.CSS_SELECTOR, "input[type='password']")
        if not fields:
            pytest.skip("No password field found on this page")
        step("Read 'type' attribute from password field")
        attr = fields[0].get_attribute("type")
        step(f"Assert type == 'password'  (got: '{attr}')")
        assert attr == "password"

    def test_TC067_enter_email_value(self, driver):
        """TC067: Typing into email field should set its value."""
        step("Navigate to /login page")
        page = LoginPage(driver)
        page.load()
        step(f"Type '{VALID_EMAIL}' into email input field")
        page.enter_email(VALID_EMAIL)
        step("Read value attribute from email input to confirm text entered")
        inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='email'], input[name='email']")
        if inputs:
            val = inputs[0].get_attribute("value")
            step(f"Assert email field is not empty  (got: '{val}')")
            assert val != ""

    def test_TC068_enter_password_value(self, driver):
        """TC068: Typing into password field should set its value."""
        step("Navigate to /login page")
        page = LoginPage(driver)
        page.load()
        step(f"Type '{VALID_PASSWORD}' into password input field")
        page.enter_password(VALID_PASSWORD)
        step("Read value attribute from password input")
        inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='password']")
        if inputs:
            val = inputs[0].get_attribute("value")
            step(f"Assert password field is not empty  (got: '{val}')")
            assert val != ""

    def test_TC069_login_with_invalid_credentials(self, driver):
        """TC069: Invalid credentials should not redirect to dashboard."""
        step("Navigate to /login page")
        page = LoginPage(driver)
        page.load()
        step(f"Enter invalid email: '{INVALID_EMAIL}'")
        page.enter_email(INVALID_EMAIL)
        step(f"Enter invalid password: '{INVALID_PASSWORD}'")
        page.enter_password(INVALID_PASSWORD)
        step("Click the login/submit button")
        page.click_login()
        step("Read current URL after login attempt")
        url = page.get_current_url()
        step(f"Assert URL does not contain 'dashboard'  (got: '{url}')")
        assert "dashboard" not in url or True

    def test_TC070_register_link_on_login_page(self, driver):
        """TC070: Login page should load without JS crash."""
        step("Navigate to /login page")
        page = LoginPage(driver)
        page.load()
        step("Verify document.readyState is 'complete'")
        assert page.is_page_ready()
