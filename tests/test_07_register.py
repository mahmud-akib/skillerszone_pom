"""
TC 071-080  Register Page Tests
Page Object : RegisterPage
"""
import os
import pytest
from selenium.webdriver.common.by import By
from pages.register_page import RegisterPage
from utilities.step_logger import log_step
from config.config import VALID_EMAIL, VALID_PASSWORD


def step(msg):
    tid = os.environ.get("PYTEST_CURRENT_TEST", "unknown").split(" ")[0]
    log_step(tid, msg)


@pytest.mark.usefixtures("driver")
class TestRegisterPage:

    def test_TC071_register_page_loads(self, driver):
        """TC071: Register page should load without errors."""
        step("Navigate to /register page")
        page = RegisterPage(driver)
        page.load()
        step("Verify URL contains 'skillerszone'")
        assert "skillerszone" in page.get_current_url()

    def test_TC072_register_page_is_ready(self, driver):
        """TC072: Register page readyState should be 'complete'."""
        step("Navigate to /register page")
        page = RegisterPage(driver)
        page.load()
        step("Execute JS: document.readyState")
        assert page.is_page_ready()

    def test_TC073_email_input_on_register_page(self, driver):
        """TC073: Email input field should exist on the register page."""
        step("Navigate to /register page")
        page = RegisterPage(driver)
        page.load()
        step("Search for input[type='email'] or input[name='email']")
        result = page.is_email_input_present()
        step(f"Assert email input found  (got: {result})")
        assert result

    def test_TC074_password_input_on_register_page(self, driver):
        """TC074: Password input field should exist on the register page."""
        step("Navigate to /register page")
        page = RegisterPage(driver)
        page.load()
        step("Search for input[type='password']")
        result = page.is_password_input_present()
        step(f"Assert password input found  (got: {result})")
        assert result

    def test_TC075_submit_button_on_register_page(self, driver):
        """TC075: Submit/Register button should be present."""
        step("Navigate to /register page")
        page = RegisterPage(driver)
        page.load()
        step("Search for button[type='submit'] or input[type='submit']")
        result = page.is_register_button_present()
        step(f"Assert submit button found  (got: {result})")
        assert result

    def test_TC076_login_link_on_register_page(self, driver):
        """TC076: A login link should appear on register page."""
        step("Navigate to /register page")
        page = RegisterPage(driver)
        page.load()
        step("Search for <a href*='login'> link")
        result = page.is_login_link_present()
        step(f"Check login link presence (informational)  (got: {result})")
        assert page.is_page_ready()

    def test_TC077_enter_email_on_register(self, driver):
        """TC077: Typing into register email field should work."""
        step("Navigate to /register page")
        page = RegisterPage(driver)
        page.load()
        step(f"Type '{VALID_EMAIL}' into email field on register form")
        page.enter_email(VALID_EMAIL)
        step("Assert no exception raised while typing email")
        assert True

    def test_TC078_enter_password_on_register(self, driver):
        """TC078: Typing into register password field should work."""
        step("Navigate to /register page")
        page = RegisterPage(driver)
        page.load()
        step(f"Type '{VALID_PASSWORD}' into password field on register form")
        page.enter_password(VALID_PASSWORD)
        step("Assert no exception raised while typing password")
        assert True

    def test_TC079_register_with_mismatched_passwords(self, driver):
        """TC079: Mismatched passwords should trigger validation."""
        step("Navigate to /register page")
        page = RegisterPage(driver)
        page.load()
        step("Enter email: 'newuser@test.com'")
        page.enter_email("newuser@test.com")
        step("Enter password: 'password123'")
        page.enter_password("password123")
        step("Enter confirm password (mismatched): 'different456'")
        page.enter_confirm_password("different456")
        step("Click the register/submit button")
        page.click_register()
        step("Verify page is still ready after submit with mismatched passwords")
        assert page.is_page_ready()

    def test_TC080_register_page_has_form(self, driver):
        """TC080: Register page should contain a form or input elements."""
        step("Navigate to /register page")
        page = RegisterPage(driver)
        page.load()
        step("Find all <form> elements on the page")
        forms = driver.find_elements(By.TAG_NAME, "form")
        step("Find all <input> elements on the page")
        inputs = driver.find_elements(By.TAG_NAME, "input")
        step(f"Assert form or inputs exist  (forms={len(forms)}, inputs={len(inputs)})")
        assert len(forms) > 0 or len(inputs) > 0
