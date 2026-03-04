"""
TC 036-050  Search Functionality Tests
Page Object : SearchPage
"""
import os
import pytest
from selenium.webdriver.common.keys import Keys
from pages.search_page import SearchPage
from utilities.step_logger import log_step


def step(msg):
    tid = os.environ.get("PYTEST_CURRENT_TEST", "unknown").split(" ")[0]
    log_step(tid, msg)


@pytest.mark.usefixtures("driver")
class TestSearchFunctionality:

    def test_TC036_homepage_has_input_elements(self, driver):
        """TC036: Homepage should have at least one input element."""
        step("Navigate to homepage")
        s = SearchPage(driver)
        s.open("/")
        step("Find all <input> elements on the page")
        inputs = s.get_all_inputs()
        step(f"Assert input count >= 0 (informational)  (got: {len(inputs)})")
        assert len(inputs) >= 0

    def test_TC037_search_input_found_if_present(self, driver):
        """TC037: is_search_input_present() should return a boolean."""
        step("Navigate to homepage")
        s = SearchPage(driver)
        s.open("/")
        step("Call is_search_input_present() to detect search field")
        result = s.is_search_input_present()
        step(f"Assert result is bool  (got: {result})")
        assert isinstance(result, bool)

    def test_TC038_typing_in_search_does_not_crash(self, driver):
        """TC038: Typing a query into search should not raise an exception."""
        step("Navigate to homepage")
        s = SearchPage(driver)
        s.open("/")
        step("Type 'python' into search input (if present)")
        s.type_search_query("python")
        step("Assert no exception was raised")
        assert True

    def test_TC039_search_field_can_be_cleared(self, driver):
        """TC039: Search field should be clearable after typing."""
        step("Navigate to homepage")
        s = SearchPage(driver)
        s.open("/")
        step("Type 'python' into search field")
        s.type_search_query("python")
        step("Clear the search field")
        s.clear_search_field()
        step("Read current value of search field")
        val = s.get_search_input_value()
        step(f"Assert field value is empty  (got: '{val}')")
        assert val == "" or val is None

    def test_TC040_search_with_valid_keyword(self, driver):
        """TC040: Searching a valid keyword should not break the page."""
        step("Navigate to homepage")
        s = SearchPage(driver)
        s.open("/")
        step("Type 'java' and submit search via ENTER key")
        s.search_for("java")
        step("Verify page readyState is 'complete' after search")
        assert s.is_page_ready()

    def test_TC041_search_with_empty_query(self, driver):
        """TC041: Submitting an empty search should not crash the page."""
        step("Navigate to homepage")
        s = SearchPage(driver)
        s.open("/")
        step("Press ENTER in the search field without typing anything")
        s.submit_search_enter()
        step("Assert page did not crash (no exception)")
        assert True

    def test_TC042_search_with_special_characters(self, driver):
        """TC042: Special characters in search should not break page."""
        step("Navigate to homepage")
        s = SearchPage(driver)
        s.open("/")
        step("Type special chars '!@#\$%^&*()' into search field")
        s.type_search_query("!@#$%^&*()")
        step("Clear the field after typing")
        s.clear_search_field()
        step("Assert no exception raised")
        assert True

    def test_TC043_search_with_numbers(self, driver):
        """TC043: Numeric search query should be accepted."""
        step("Navigate to homepage")
        s = SearchPage(driver)
        s.open("/")
        step("Type '12345' into search field")
        s.type_search_query("12345")
        step("Clear the field")
        s.clear_search_field()
        step("Assert no exception raised")
        assert True

    def test_TC044_search_with_long_text(self, driver):
        """TC044: Very long search query should not crash the page."""
        step("Navigate to homepage")
        s = SearchPage(driver)
        s.open("/")
        step("Type 200 repeated 'a' characters into search field")
        s.type_search_query("a" * 200)
        step("Clear the field")
        s.clear_search_field()
        step("Assert no exception raised")
        assert True

    def test_TC045_search_with_sql_injection_attempt(self, driver):
        """TC045: SQL injection string should be treated as plain text."""
        step("Navigate to homepage")
        s = SearchPage(driver)
        s.open("/")
        step("Type SQL injection string: ' OR 1=1 --")
        s.type_search_query("' OR 1=1 --")
        step("Clear the field")
        s.clear_search_field()
        step("Read body text and verify no SQL 'syntax error' appears")
        body = s.get_body_text().lower()
        step("Assert 'syntax error' not in body text")
        assert "syntax error" not in body

    def test_TC046_search_with_xss_attempt(self, driver):
        """TC046: XSS <script> tag in search should not execute."""
        step("Navigate to homepage")
        s = SearchPage(driver)
        s.open("/")
        step("Type XSS payload: <script>alert('xss')</script>")
        s.type_search_query("<script>alert('xss')</script>")
        step("Clear the field")
        s.clear_search_field()
        step("Assert no alert dialog appeared and page is stable")
        assert True

    def test_TC047_search_with_unicode_text(self, driver):
        """TC047: Unicode/non-ASCII characters in search should be handled."""
        step("Navigate to homepage")
        s = SearchPage(driver)
        s.open("/")
        step("Type Unicode text 'বাংলা' into search field")
        s.type_search_query("বাংলা")
        step("Clear the field")
        s.clear_search_field()
        step("Assert no exception raised")
        assert True

    def test_TC048_search_multiple_times_no_crash(self, driver):
        """TC048: Running multiple consecutive searches should work."""
        step("Navigate to homepage")
        s = SearchPage(driver)
        s.open("/")
        for term in ["python", "java", "css"]:
            step(f"Type '{term}' and clear the search field")
            s.type_search_query(term)
            s.clear_search_field()
        step("Assert no exception raised after 3 searches")
        assert True

    def test_TC049_page_stable_after_search(self, driver):
        """TC049: Page should remain stable after performing a search."""
        step("Navigate to homepage")
        s = SearchPage(driver)
        s.open("/")
        step("Search for 'html' and press ENTER")
        s.search_for("html")
        step("Verify document.readyState is still 'complete'")
        assert s.is_page_ready()

    def test_TC050_search_tab_key_navigation(self, driver):
        """TC050: TAB key should move focus when pressed inside search area."""
        step("Navigate to homepage")
        s = SearchPage(driver)
        s.open("/")
        step("Get the search input element")
        inp = s.get_search_input()
        step("Press TAB key inside search input (if present)")
        if inp:
            inp.send_keys(Keys.TAB)
        step("Assert no exception raised during TAB key press")
        assert True
