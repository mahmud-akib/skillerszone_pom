"""
SearchPage – Page Object for search functionality on skillerszone.com
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage


class SearchPage(BasePage):

    # ── Locators ──────────────────────────────────────────────────────────────
    SEARCH_INPUT        = (By.CSS_SELECTOR, "input[type='search']")
    SEARCH_INPUT_TEXT   = (By.CSS_SELECTOR, "input[type='text']")
    SEARCH_ANY_INPUT    = (By.CSS_SELECTOR, "input[type='search'], input[type='text'], input[placeholder*='search' i], input[placeholder*='Search' i]")
    SEARCH_BUTTON       = (By.CSS_SELECTOR, "button[type='submit'], .search-btn, [class*='search'] button")
    SEARCH_RESULTS      = (By.CSS_SELECTOR, ".search-results, .results, [class*='result']")
    NO_RESULTS_MSG      = (By.CSS_SELECTOR, ".no-results, .empty, [class*='no-result']")

    def __init__(self, driver):
        super().__init__(driver)

    # ── Actions ───────────────────────────────────────────────────────────────

    def get_search_input(self):
        inputs = self.driver.find_elements(*self.SEARCH_ANY_INPUT)
        visible = [i for i in inputs if i.is_displayed()]
        return visible[0] if visible else None

    def is_search_input_present(self):
        return self.get_search_input() is not None

    def type_search_query(self, query):
        inp = self.get_search_input()
        if inp:
            inp.clear()
            inp.send_keys(query)

    def clear_search_field(self):
        inp = self.get_search_input()
        if inp:
            inp.clear()

    def submit_search_enter(self):
        inp = self.get_search_input()
        if inp:
            inp.send_keys(Keys.RETURN)
            self.sleep(1)

    def submit_search_button(self):
        buttons = self.driver.find_elements(*self.SEARCH_BUTTON)
        if buttons:
            buttons[0].click()
            self.sleep(1)

    def search_for(self, query):
        self.type_search_query(query)
        self.submit_search_enter()

    def get_search_input_value(self):
        inp = self.get_search_input()
        if inp:
            return inp.get_attribute("value")
        return ""

    def get_search_results(self):
        return self.driver.find_elements(*self.SEARCH_RESULTS)

    def has_results(self):
        return len(self.get_search_results()) > 0
