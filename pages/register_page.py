"""
RegisterPage – Page Object for https://skillerszone.com/register
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegisterPage(BasePage):

    # ── Locators ──────────────────────────────────────────────────────────────
    NAME_INPUT          = (By.CSS_SELECTOR, "input[name='name'], input[placeholder*='name' i], input[type='text']:first-of-type")
    EMAIL_INPUT         = (By.CSS_SELECTOR, "input[type='email'], input[name='email']")
    PASSWORD_INPUT      = (By.CSS_SELECTOR, "input[type='password']:first-of-type, input[name='password']")
    CONFIRM_PASSWORD    = (By.CSS_SELECTOR, "input[name='password_confirmation'], input[name='confirm_password'], input[type='password']:nth-of-type(2)")
    REGISTER_BUTTON     = (By.CSS_SELECTOR, "button[type='submit'], input[type='submit']")
    LOGIN_LINK          = (By.CSS_SELECTOR, "a[href*='login']")
    TERMS_CHECKBOX      = (By.CSS_SELECTOR, "input[type='checkbox'][name*='terms'], input[id*='terms']")
    ERROR_MESSAGE       = (By.CSS_SELECTOR, ".error, .alert-danger, [class*='error']")
    PAGE_HEADING        = (By.CSS_SELECTOR, "h1, h2, .page-title")

    def __init__(self, driver):
        super().__init__(driver)

    # ── Actions ───────────────────────────────────────────────────────────────

    def load(self):
        self.open("/register")
        return self

    def enter_name(self, name):
        fields = self.driver.find_elements(*self.NAME_INPUT)
        if fields:
            fields[0].clear()
            fields[0].send_keys(name)

    def enter_email(self, email):
        fields = self.driver.find_elements(*self.EMAIL_INPUT)
        if fields:
            fields[0].clear()
            fields[0].send_keys(email)

    def enter_password(self, password):
        fields = self.driver.find_elements(*self.PASSWORD_INPUT)
        if fields:
            fields[0].clear()
            fields[0].send_keys(password)

    def enter_confirm_password(self, password):
        fields = self.driver.find_elements(*self.CONFIRM_PASSWORD)
        if fields:
            fields[0].clear()
            fields[0].send_keys(password)

    def click_register(self):
        buttons = self.driver.find_elements(*self.REGISTER_BUTTON)
        if buttons:
            buttons[0].click()
            self.sleep(1)

    def register(self, name, email, password, confirm=None):
        self.enter_name(name)
        self.enter_email(email)
        self.enter_password(password)
        self.enter_confirm_password(confirm or password)
        self.click_register()

    def is_name_input_present(self):
        return len(self.driver.find_elements(*self.NAME_INPUT)) > 0

    def is_email_input_present(self):
        return len(self.driver.find_elements(*self.EMAIL_INPUT)) > 0

    def is_password_input_present(self):
        return len(self.driver.find_elements(*self.PASSWORD_INPUT)) > 0

    def is_register_button_present(self):
        return len(self.driver.find_elements(*self.REGISTER_BUTTON)) > 0

    def is_login_link_present(self):
        return len(self.driver.find_elements(*self.LOGIN_LINK)) > 0

    def has_error(self):
        return len(self.driver.find_elements(*self.ERROR_MESSAGE)) > 0

    def get_page_heading(self):
        headings = self.driver.find_elements(*self.PAGE_HEADING)
        return headings[0].text if headings else ""
