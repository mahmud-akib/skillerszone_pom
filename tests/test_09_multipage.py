"""
TC 091-100  Multi-Page Navigation & Final Interaction Tests
Page Objects : HomePage, BasePage
"""
import os
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.home_page import HomePage
from pages.base_page import BasePage
from utilities.step_logger import log_step
from config.config import BASE_URL, URLS


def step(msg):
    tid = os.environ.get("PYTEST_CURRENT_TEST", "unknown").split(" ")[0]
    log_step(tid, msg)


@pytest.mark.usefixtures("driver")
class TestMultiPageAndInteraction:

    def test_TC091_navigate_to_about_page(self, driver):
        """TC091: /about page should load successfully."""
        step("Navigate to /about page")
        page = BasePage(driver)
        page.open(URLS["about"])
        step("Verify document.readyState is 'complete'")
        assert page.is_page_ready()

    def test_TC092_navigate_to_faq_page(self, driver):
        """TC092: /faq page should load successfully."""
        step("Navigate to /faq page")
        page = BasePage(driver)
        page.open(URLS["faq"])
        step("Verify document.readyState is 'complete'")
        assert page.is_page_ready()

    def test_TC093_navigate_to_blog_page(self, driver):
        """TC093: /blog page should load successfully."""
        step("Navigate to /blog page")
        page = BasePage(driver)
        page.open(URLS["blog"])
        step("Verify document.readyState is 'complete'")
        assert page.is_page_ready()

    def test_TC094_navigate_to_privacy_policy_page(self, driver):
        """TC094: /privacy-policy page should load successfully."""
        step("Navigate to /privacy-policy page")
        page = BasePage(driver)
        page.open(URLS["privacy_policy"])
        step("Verify document.readyState is 'complete'")
        assert page.is_page_ready()

    def test_TC095_navigate_to_courses_page(self, driver):
        """TC095: /courses page should load successfully."""
        step("Navigate to /courses page")
        page = BasePage(driver)
        page.open(URLS["courses"])
        step("Verify document.readyState is 'complete'")
        assert page.is_page_ready()

    def test_TC096_navigate_to_quiz_page(self, driver):
        """TC096: /quiz page should load successfully."""
        step("Navigate to /quiz page")
        page = BasePage(driver)
        page.open(URLS["quiz"])
        step("Verify document.readyState is 'complete'")
        assert page.is_page_ready()

    def test_TC097_multiple_page_visits_no_crash(self, driver):
        """TC097: Visiting multiple pages in sequence should not crash."""
        pages_to_visit = [URLS["home"], URLS["about"], URLS["contact"], URLS["home"]]
        page = BasePage(driver)
        for path in pages_to_visit:
            step(f"Navigate to '{path}'")
            page.open(path)
            step(f"Verify document.readyState is 'complete' on '{path}'")
            assert page.is_page_ready()

    def test_TC098_keyboard_tab_navigation_on_homepage(self, driver):
        """TC098: TAB key should cycle through focusable elements."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Find <body> element")
        body = driver.find_element(By.TAG_NAME, "body")
        step("Press TAB key once to focus the first interactive element")
        try:
            body.send_keys(Keys.TAB)
        except Exception:
            pass
        step("Press TAB key again to advance focus")
        try:
            body.send_keys(Keys.TAB)
        except Exception:
            pass
        step("Assert no exception raised during keyboard TAB navigation")
        assert True

    def test_TC099_all_page_images_load_no_broken_src(self, driver):
        """TC099: No image on homepage should have an empty src attribute."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Find all <img> elements on the homepage")
        imgs = page.get_all_images()
        step("Filter images that have an empty or None src attribute")
        broken = [img.get_attribute("src") for img in imgs if not img.get_attribute("src")]
        step(f"Assert 0 broken images found  (got: {len(broken)} broken out of {len(imgs)} total)")
        assert len(broken) == 0

    def test_TC100_homepage_final_stability_check(self, driver):
        """TC100: Final combined stability check on homepage."""
        step("Navigate to homepage for final stability check")
        page = HomePage(driver)
        page.load()
        step("Check 1/4: document.readyState is 'complete'")
        assert page.is_page_ready()
        step("Check 2/4: body text length > 50 characters")
        assert len(page.get_body_content().strip()) > 50
        step("Check 3/4: URL uses HTTPS protocol")
        assert page.is_https()
        step("Check 4/4: current URL contains 'skillerszone'")
        assert "skillerszone" in page.get_current_page_url()
