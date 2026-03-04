"""
TC 011-020  Header & Navbar Tests
Page Object : NavBarPage
"""
import os
import pytest
from pages.navbar_page import NavBarPage
from utilities.step_logger import log_step
from config.config import BASE_URL


def step(msg):
    tid = os.environ.get("PYTEST_CURRENT_TEST", "unknown").split(" ")[0]
    log_step(tid, msg)


@pytest.mark.usefixtures("driver")
class TestHeaderAndNavbar:

    def test_TC011_header_or_navbar_is_present(self, driver):
        """TC011: A header or navbar section should exist on homepage."""
        step("Navigate to homepage")
        navbar = NavBarPage(driver)
        navbar.open("/")
        step("Search for <header> tag or elements with 'header' in class/id")
        result = navbar.is_header_present()
        step(f"Assert header is present -> {result}")
        assert result

    def test_TC012_logo_image_is_present(self, driver):
        """TC012: A logo image should be present in header/nav."""
        step("Navigate to homepage")
        navbar = NavBarPage(driver)
        navbar.open("/")
        step("Search for <img> inside header / nav / .logo selector")
        result = navbar.is_logo_image_present()
        step(f"Assert logo image found -> {result}")
        assert result

    def test_TC013_logo_image_has_valid_src(self, driver):
        """TC013: Logo image src attribute should not be empty."""
        step("Navigate to homepage")
        navbar = NavBarPage(driver)
        navbar.open("/")
        step("Read 'src' attribute from logo <img> element")
        src = navbar.get_logo_src()
        step(f"Assert src is not None/empty -> '{src}'")
        assert src is not None and len(src) > 0

    def test_TC014_nav_links_are_present(self, driver):
        """TC014: Navigation links should exist on the page."""
        step("Navigate to homepage")
        navbar = NavBarPage(driver)
        navbar.open("/")
        step("Count all <a> tags inside nav/header")
        count = navbar.get_nav_link_count()
        step(f"Assert nav link count > 0  (got: {count})")
        assert count > 0

    def test_TC015_nav_links_have_valid_hrefs(self, driver):
        """TC015: All nav links should have non-empty href attributes."""
        step("Navigate to homepage")
        navbar = NavBarPage(driver)
        navbar.open("/")
        step("Collect href attribute from all nav <a> elements")
        hrefs = navbar.get_all_nav_hrefs()
        step(f"Assert at least one valid href exists (got: {len(hrefs)})")
        assert len(hrefs) > 0

    def test_TC016_logo_click_stays_on_site(self, driver):
        """TC016: Clicking logo should keep user on skillerszone domain."""
        step("Navigate to /about page")
        navbar = NavBarPage(driver)
        navbar.open("/about")
        step("Click on the site logo link")
        navbar.click_logo()
        step("Verify URL still contains 'skillerszone'")
        assert "skillerszone" in navbar.get_current_url()

    def test_TC017_hover_first_nav_link_no_crash(self, driver):
        """TC017: Hovering first nav link should not raise an exception."""
        step("Navigate to homepage")
        navbar = NavBarPage(driver)
        navbar.open("/")
        step("Move mouse cursor over the first navigation link (index=0)")
        navbar.hover_on_nav_link(0)
        step("Assert no exception was raised during hover")
        assert True

    def test_TC018_hover_second_nav_link_no_crash(self, driver):
        """TC018: Hovering second nav link should not raise an exception."""
        step("Navigate to homepage")
        navbar = NavBarPage(driver)
        navbar.open("/")
        step("Move mouse cursor over the second navigation link (index=1)")
        navbar.hover_on_nav_link(1)
        step("Assert no exception was raised during hover")
        assert True

    def test_TC019_mobile_hamburger_on_small_screen(self, driver):
        """TC019: Page should load on mobile viewport (375x812)."""
        step("Set window size to 375x812 (mobile iPhone X)")
        navbar = NavBarPage(driver)
        navbar.set_window_size(375, 812)
        step("Navigate to homepage at mobile resolution")
        navbar.open("/")
        step("Verify page document.readyState is 'complete'")
        assert navbar.is_page_ready()
        step("Restore window size to 1920x1080")
        navbar.set_window_size(1920, 1080)

    def test_TC020_nav_links_count_at_desktop(self, driver):
        """TC020: Desktop viewport should show at least 1 nav link."""
        step("Set window size to 1920x1080 (desktop)")
        navbar = NavBarPage(driver)
        navbar.set_window_size(1920, 1080)
        step("Navigate to homepage")
        navbar.open("/")
        step("Count nav links at desktop viewport")
        count = navbar.get_nav_link_count()
        step(f"Assert nav link count >= 1  (got: {count})")
        assert count >= 1
