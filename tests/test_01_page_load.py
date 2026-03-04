"""
TC 001-010  Page Load & Navigation Tests
Page Object : HomePage, BasePage
"""
import os
import pytest
from pages.home_page import HomePage
from utilities.step_logger import log_step
from config.config import BASE_URL


def step(msg):
    tid = os.environ.get("PYTEST_CURRENT_TEST", "unknown").split(" ")[0]
    log_step(tid, msg)


@pytest.mark.usefixtures("driver")
class TestPageLoadNavigation:

    def test_TC001_homepage_loads_successfully(self, driver):
        """TC001: Homepage should load without errors."""
        step("Open browser and navigate to https://skillerszone.com")
        page = HomePage(driver)
        page.load()
        step("Verify current URL contains 'skillerszone'")
        assert "skillerszone" in page.get_current_page_url()

    def test_TC002_page_title_is_not_empty(self, driver):
        """TC002: Page title should not be empty."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Retrieve the page <title> tag value")
        title = page.get_page_title()
        step(f"Assert title length > 0  (got: '{title}')")
        assert len(title) > 0

    def test_TC003_page_title_contains_brand_keyword(self, driver):
        """TC003: Page title should contain a brand-related keyword."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Read page title and convert to lowercase")
        title = page.get_page_title().lower()
        step(f"Assert title contains one of: skiller/zone/skill/learn/quiz  (got: '{title}')")
        assert any(k in title for k in ["skiller", "zone", "skill", "learn", "quiz"])

    def test_TC004_page_uses_https(self, driver):
        """TC004: Site should be served over HTTPS."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Check that current URL starts with 'https://'")
        assert page.is_https()

    def test_TC005_body_is_visible(self, driver):
        """TC005: Body element should be visible on the page."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Verify <body> tag is visible in the DOM")
        assert page.is_body_visible()

    def test_TC006_page_is_ready_state_complete(self, driver):
        """TC006: document.readyState should equal 'complete'."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Execute JS: document.readyState and assert it equals 'complete'")
        assert page.is_page_ready()

    def test_TC007_back_navigation_works(self, driver):
        """TC007: Browser back button should navigate correctly."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Navigate to /about page")
        driver.get(BASE_URL + "/about")
        step("Click browser Back button")
        page.go_back()
        step("Verify URL still contains 'skillerszone' after going back")
        assert "skillerszone" in page.get_current_page_url()

    def test_TC008_forward_navigation_works(self, driver):
        """TC008: Browser forward button should navigate correctly."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Navigate to /about page")
        driver.get(BASE_URL + "/about")
        step("Click browser Back button")
        page.go_back()
        step("Click browser Forward button")
        page.go_forward()
        step("Verify URL still contains 'skillerszone'")
        assert "skillerszone" in page.get_current_page_url()

    def test_TC009_page_refresh_works(self, driver):
        """TC009: Page should reload successfully after refresh."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Refresh the page via driver.refresh()")
        page.refresh()
        step("Verify document.readyState is 'complete' after refresh")
        assert page.is_page_ready()

    def test_TC010_no_500_or_404_on_homepage(self, driver):
        """TC010: Homepage should not display a 404 or 500 error."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Read body text and convert to lowercase")
        body = page.get_body_content().lower()
        step("Assert body does not contain '404' or '500'")
        assert "404" not in body and "500" not in body
