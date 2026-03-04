"""
ContactPage – Page Object for https://skillerszone.com/contact
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ContactPage(BasePage):

    # ── Locators ──────────────────────────────────────────────────────────────
    NAME_INPUT      = (By.CSS_SELECTOR, "input[name='name'], input[placeholder*='name' i]")
    EMAIL_INPUT     = (By.CSS_SELECTOR, "input[type='email'], input[name='email']")
    SUBJECT_INPUT   = (By.CSS_SELECTOR, "input[name='subject'], input[placeholder*='subject' i]")
    MESSAGE_AREA    = (By.CSS_SELECTOR, "textarea, textarea[name='message']")
    SUBMIT_BUTTON   = (By.CSS_SELECTOR, "button[type='submit'], input[type='submit']")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".success, .alert-success, [class*='success']")
    ERROR_MESSAGE   = (By.CSS_SELECTOR, ".error, .alert-danger, [class*='error']")
    PAGE_HEADING    = (By.CSS_SELECTOR, "h1, h2, .page-title")

    def __init__(self, driver):
        super().__init__(driver)

    # ── Actions ───────────────────────────────────────────────────────────────

    def load(self):
        self.open("/contact")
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

    def enter_subject(self, subject):
        fields = self.driver.find_elements(*self.SUBJECT_INPUT)
        if fields:
            fields[0].clear()
            fields[0].send_keys(subject)

    def enter_message(self, message):
        fields = self.driver.find_elements(*self.MESSAGE_AREA)
        if fields:
            fields[0].clear()
            fields[0].send_keys(message)

    def click_submit(self):
        buttons = self.driver.find_elements(*self.SUBMIT_BUTTON)
        if buttons:
            buttons[0].click()
            self.sleep(1)

    def fill_and_submit(self, name, email, subject, message):
        self.enter_name(name)
        self.enter_email(email)
        self.enter_subject(subject)
        self.enter_message(message)
        self.click_submit()

    def is_contact_form_present(self):
        forms = self.driver.find_elements(By.TAG_NAME, "form")
        return len(forms) > 0

    def is_textarea_present(self):
        return len(self.driver.find_elements(*self.MESSAGE_AREA)) > 0

    def has_success_message(self):
        return len(self.driver.find_elements(*self.SUCCESS_MESSAGE)) > 0

    def has_error_message(self):
        return len(self.driver.find_elements(*self.ERROR_MESSAGE)) > 0
