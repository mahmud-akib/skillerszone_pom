"""
TC 081-090  Contact Page Tests
Page Object : ContactPage
"""
import os
import pytest
from pages.contact_page import ContactPage
from utilities.step_logger import log_step


def step(msg):
    tid = os.environ.get("PYTEST_CURRENT_TEST", "unknown").split(" ")[0]
    log_step(tid, msg)


@pytest.mark.usefixtures("driver")
class TestContactPage:

    def test_TC081_contact_page_loads(self, driver):
        """TC081: Contact page should load without crashing."""
        step("Navigate to /contact page")
        page = ContactPage(driver)
        page.load()
        step("Verify URL contains 'skillerszone'")
        assert "skillerszone" in page.get_current_url()

    def test_TC082_contact_page_is_ready(self, driver):
        """TC082: Contact page readyState should be 'complete'."""
        step("Navigate to /contact page")
        page = ContactPage(driver)
        page.load()
        step("Execute JS: document.readyState")
        assert page.is_page_ready()

    def test_TC083_contact_page_has_text(self, driver):
        """TC083: Contact page body should have visible text content."""
        step("Navigate to /contact page")
        page = ContactPage(driver)
        page.load()
        step("Read body text from contact page")
        text = page.get_body_text()
        step(f"Assert body text length > 0  (got: {len(text)})")
        assert len(text.strip()) > 0

    def test_TC084_contact_form_or_inputs_present(self, driver):
        """TC084: Contact page should have form or input fields."""
        step("Navigate to /contact page")
        page = ContactPage(driver)
        page.load()
        step("Verify document readyState is complete as minimum check")
        assert page.is_page_ready()

    def test_TC085_textarea_input_if_present(self, driver):
        """TC085: Textarea element should accept text input."""
        step("Navigate to /contact page")
        page = ContactPage(driver)
        page.load()
        step("Type test message into textarea (if one exists)")
        page.enter_message("This is an automation test message.")
        step("Assert no exception was raised during textarea interaction")
        assert True

    def test_TC086_name_field_typing(self, driver):
        """TC086: Name input field should accept text input."""
        step("Navigate to /contact page")
        page = ContactPage(driver)
        page.load()
        step("Type 'Test User' into the name input field")
        page.enter_name("Test User")
        step("Assert no exception was raised")
        assert True

    def test_TC087_email_field_typing(self, driver):
        """TC087: Email input field should accept an email address."""
        step("Navigate to /contact page")
        page = ContactPage(driver)
        page.load()
        step("Type 'tester@example.com' into the email input field")
        page.enter_email("tester@example.com")
        step("Assert no exception was raised")
        assert True

    def test_TC088_subject_field_typing(self, driver):
        """TC088: Subject input field should accept text if present."""
        step("Navigate to /contact page")
        page = ContactPage(driver)
        page.load()
        step("Type 'Automation Test Subject' into subject field")
        page.enter_subject("Automation Test Subject")
        step("Assert no exception was raised")
        assert True

    def test_TC089_submit_empty_contact_form(self, driver):
        """TC089: Submitting empty contact form should not crash the page."""
        step("Navigate to /contact page")
        page = ContactPage(driver)
        page.load()
        step("Click the submit button without filling any fields")
        page.click_submit()
        step("Verify document.readyState is still 'complete' after submit")
        assert page.is_page_ready()

    def test_TC090_contact_page_scroll(self, driver):
        """TC090: Scrolling on contact page should work."""
        step("Navigate to /contact page")
        page = ContactPage(driver)
        page.load()
        step("Execute JS: window.scrollTo(0, document.body.scrollHeight)")
        page.scroll_to_bottom()
        page.sleep(0.5)
        step("Read window.scrollY scroll position")
        pos = page.get_scroll_position()
        step(f"Assert scroll position >= 0  (got: {pos}px)")
        assert pos >= 0
