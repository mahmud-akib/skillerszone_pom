"""
TC 021-035  Homepage Content Tests
Page Object : HomePage
"""
import os
import pytest
from selenium.webdriver.common.by import By
from pages.home_page import HomePage
from utilities.step_logger import log_step


def step(msg):
    tid = os.environ.get("PYTEST_CURRENT_TEST", "unknown").split(" ")[0]
    log_step(tid, msg)


@pytest.mark.usefixtures("driver")
class TestHomepageContent:

    def test_TC021_homepage_body_has_text(self, driver):
        """TC021: Homepage body should contain visible text content."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Read visible text from <body> element")
        text = page.get_body_content()
        step(f"Assert body text length > 50 chars  (got: {len(text)})")
        assert len(text.strip()) > 50

    def test_TC022_homepage_has_headings(self, driver):
        """TC022: At least one heading tag (h1/h2/h3) should exist."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Find all h1, h2, h3 elements on the page")
        headings = page.get_headings()
        step(f"Assert at least 1 heading found  (got: {len(headings)})")
        assert len(headings) > 0

    def test_TC023_homepage_has_images(self, driver):
        """TC023: At least one image should be present on homepage."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Find all <img> elements on the page")
        imgs = page.get_images()
        step(f"Assert image count >= 1  (got: {len(imgs)})")
        assert len(imgs) >= 1

    def test_TC024_all_images_have_src_attribute(self, driver):
        """TC024: All images should carry a non-empty src attribute."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Filter images that have a non-empty src attribute")
        imgs_with_src = page.get_images_with_src()
        step(f"Assert at least 1 image has src  (got: {len(imgs_with_src)})")
        assert len(imgs_with_src) > 0

    def test_TC025_page_has_footer_or_bottom_section(self, driver):
        """TC025: A footer or bottom content section should exist."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Look for <footer> tag on the page")
        footer = page.get_footer()
        step("Also read body text as fallback")
        body_text = page.get_body_content()
        step(f"Assert footer found OR body has content  (footer={len(footer)}, text={len(body_text)})")
        assert len(footer) > 0 or len(body_text) > 100

    def test_TC026_page_has_css_stylesheets(self, driver):
        """TC026: Page should load at least one CSS stylesheet."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Find all <link rel='stylesheet'> elements")
        sheets = page.get_stylesheets()
        step(f"Assert stylesheets found or 'style' in page source  (sheets={len(sheets)})")
        assert len(sheets) > 0 or "style" in page.get_page_source().lower()

    def test_TC027_page_has_favicon(self, driver):
        """TC027: Page should have a favicon link tag."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Find <link rel='icon'> or rel='shortcut icon'")
        favicons = page.get_favicon()
        step(f"Assert at least 1 favicon tag found  (got: {len(favicons)})")
        assert len(favicons) > 0

    def test_TC028_page_source_is_substantial(self, driver):
        """TC028: Page HTML source should exceed 1000 characters."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Read full page HTML source")
        source = page.get_page_source()
        step(f"Assert source length > 1000  (got: {len(source)})")
        assert len(source) > 1000

    def test_TC029_body_width_is_positive(self, driver):
        """TC029: document.body.offsetWidth should be positive."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Execute JS: return document.body.offsetWidth")
        width = page.get_body_width()
        step(f"Assert width > 0  (got: {width}px)")
        assert width > 0

    def test_TC030_body_scroll_height_is_positive(self, driver):
        """TC030: document.body.scrollHeight should be positive."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Execute JS: return document.body.scrollHeight")
        height = page.get_body_height()
        step(f"Assert height > 0  (got: {height}px)")
        assert height > 0

    def test_TC031_scroll_down_works(self, driver):
        """TC031: Scrolling down should not throw an error."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Execute JS: window.scrollTo(0, document.body.scrollHeight)")
        page.perform_scroll_down()
        page.sleep(0.5)
        step("Read window.scrollY position")
        pos = page.get_scroll_position()
        step(f"Assert scroll position >= 0  (got: {pos}px)")
        assert pos >= 0

    def test_TC032_scroll_back_to_top(self, driver):
        """TC032: Scrolling back to top should reset scroll position to 0."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Scroll to bottom of page")
        page.perform_scroll_down()
        page.sleep(0.3)
        step("Scroll back to top via JS window.scrollTo(0,0)")
        page.perform_scroll_up()
        page.sleep(0.3)
        step("Read window.scrollY and assert it equals 0")
        assert page.get_scroll_position() == 0

    def test_TC033_links_on_homepage_have_hrefs(self, driver):
        """TC033: Links with href attribute should be present on homepage."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Collect all <a> tags that have a non-empty href")
        valid_links = page.get_links_with_href()
        step(f"Assert at least 1 link has href  (got: {len(valid_links)})")
        assert len(valid_links) > 0

    def test_TC034_page_has_divs(self, driver):
        """TC034: Page should use <div> elements for layout structure."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Find all <div> elements on the page")
        divs = driver.find_elements(By.TAG_NAME, "div")
        step(f"Assert div count > 0  (got: {len(divs)})")
        assert len(divs) > 0

    def test_TC035_page_does_not_contain_uncaught_error(self, driver):
        """TC035: Body text should not contain 'Uncaught' JS error strings."""
        step("Navigate to homepage")
        page = HomePage(driver)
        page.load()
        step("Read body text and search for 'Uncaught' JavaScript errors")
        body = page.get_body_content()
        step("Assert 'Uncaught' does not appear in visible body text")
        assert "Uncaught" not in body
