"""
LoginPage – Page Object for https://skillerszone.com/login
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):

    # ── Locators ──────────────────────────────────────────────────────────────
    EMAIL_INPUT         = (By.CSS_SELECTOR, "input[type='email'], input[name='email'], input[placeholder*='email' i]")
    PASSWORD_INPUT      = (By.CSS_SELECTOR, "input[type='password'], input[name='password']")
    LOGIN_BUTTON        = (By.CSS_SELECTOR, "button[type='submit'], input[type='submit'], .login-btn, [class*='login'] button")
    ERROR_MESSAGE       = (By.CSS_SELECTOR, ".error, .alert-danger, [class*='error'], [class*='invalid']")
    SUCCESS_MESSAGE     = (By.CSS_SELECTOR, ".success, .alert-success, [class*='success']")
    REGISTER_LINK       = (By.CSS_SELECTOR, "a[href*='register'], a[href*='signup']")
    FORGOT_PASSWORD     = (By.CSS_SELECTOR, "a[href*='forgot'], a[href*='reset']")
    REMEMBER_ME         = (By.CSS_SELECTOR, "input[type='checkbox'][name*='remember'], input[id*='remember']")
    PAGE_HEADING        = (By.CSS_SELECTOR, "h1, h2, .page-title")

    def __init__(self, driver):
        super().__init__(driver)

    # ── Actions ───────────────────────────────────────────────────────────────

    def load(self):
        self.open("/login")
        return self

    def enter_email(self, email):
        inputs = self.driver.find_elements(*self.EMAIL_INPUT)
        if inputs:
            inputs[0].clear()
            inputs[0].send_keys(email)

    def enter_password(self, password):
        inputs = self.driver.find_elements(*self.PASSWORD_INPUT)
        if inputs:
            inputs[0].clear()
            inputs[0].send_keys(password)

    def click_login(self):
        buttons = self.driver.find_elements(*self.LOGIN_BUTTON)
        if buttons:
            buttons[0].click()
            self.sleep(1)

    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()

    def is_email_input_present(self):
        return len(self.driver.find_elements(*self.EMAIL_INPUT)) > 0

    def is_password_input_present(self):
        return len(self.driver.find_elements(*self.PASSWORD_INPUT)) > 0

    def is_login_button_present(self):
        return len(self.driver.find_elements(*self.LOGIN_BUTTON)) > 0

    def get_error_message(self):
        errors = self.driver.find_elements(*self.ERROR_MESSAGE)
        if errors:
            return errors[0].text
        return ""

    def has_error(self):
        return len(self.driver.find_elements(*self.ERROR_MESSAGE)) > 0

    def is_register_link_present(self):
        return len(self.driver.find_elements(*self.REGISTER_LINK)) > 0

    def is_forgot_password_present(self):
        return len(self.driver.find_elements(*self.FORGOT_PASSWORD)) > 0

    def is_remember_me_present(self):
        return len(self.driver.find_elements(*self.REMEMBER_ME)) > 0

    def toggle_remember_me(self):
        checkboxes = self.driver.find_elements(*self.REMEMBER_ME)
        if checkboxes:
            checkboxes[0].click()

    def get_page_heading_text(self):
        headings = self.driver.find_elements(*self.PAGE_HEADING)
        return headings[0].text if headings else ""
