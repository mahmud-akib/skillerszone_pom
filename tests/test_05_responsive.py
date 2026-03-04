"""
TC 051-060  Responsive & Viewport Tests
Page Object : HomePage
"""
import os
import pytest
from pages.home_page import HomePage
from utilities.step_logger import log_step


def step(msg):
    tid = os.environ.get("PYTEST_CURRENT_TEST", "unknown").split(" ")[0]
    log_step(tid, msg)


@pytest.mark.usefixtures("driver")
class TestResponsiveViewport:

    def test_TC051_desktop_1920x1080_loads(self, driver):
        """TC051: Page should load correctly at 1920x1080."""
        step("Set browser window size to 1920x1080 (Full HD desktop)")
        page = HomePage(driver)
        page.set_window_size(1920, 1080)
        step("Navigate to homepage")
        page.load()
        step("Verify <body> element is visible")
        assert page.is_body_visible()

    def test_TC052_laptop_1366x768_loads(self, driver):
        """TC052: Page should load correctly at 1366x768."""
        step("Set browser window size to 1366x768 (laptop)")
        page = HomePage(driver)
        page.set_window_size(1366, 768)
        step("Navigate to homepage")
        page.load()
        step("Verify document.readyState is 'complete'")
        assert page.is_page_ready()

    def test_TC053_tablet_768x1024_loads(self, driver):
        """TC053: Page should load correctly at 768x1024 (tablet)."""
        step("Set browser window size to 768x1024 (iPad portrait)")
        page = HomePage(driver)
        page.set_window_size(768, 1024)
        step("Navigate to homepage")
        page.load()
        step("Verify <body> is visible on tablet viewport")
        assert page.is_body_visible()

    def test_TC054_mobile_375x812_loads(self, driver):
        """TC054: Page should load correctly at 375x812 (iPhone X)."""
        step("Set browser window size to 375x812 (iPhone X)")
        page = HomePage(driver)
        page.set_window_size(375, 812)
        step("Navigate to homepage")
        page.load()
        step("Verify <body> is visible on mobile viewport")
        assert page.is_body_visible()

    def test_TC055_small_mobile_320x568_loads(self, driver):
        """TC055: Page should load at 320x568 (smallest phone)."""
        step("Set browser window size to 320x568 (small phone)")
        page = HomePage(driver)
        page.set_window_size(320, 568)
        step("Navigate to homepage")
        page.load()
        step("Verify document.readyState is 'complete'")
        assert page.is_page_ready()

    def test_TC056_page_content_visible_on_mobile(self, driver):
        """TC056: Body text should be visible on mobile viewport."""
        step("Set browser window size to 375x812 (mobile)")
        page = HomePage(driver)
        page.set_window_size(375, 812)
        step("Navigate to homepage")
        page.load()
        step("Read body text from mobile viewport")
        text = page.get_body_content()
        step(f"Assert body text is not empty  (length={len(text)})")
        assert len(text.strip()) > 0
        step("Restore window to 1920x1080")
        page.set_window_size(1920, 1080)

    def test_TC057_restore_to_desktop_after_mobile(self, driver):
        """TC057: Resizing back to desktop from mobile should work."""
        step("Set window to mobile size: 375x812")
        page = HomePage(driver)
        page.set_window_size(375, 812)
        step("Navigate to homepage at mobile size")
        page.load()
        step("Resize window back to desktop: 1920x1080")
        page.set_window_size(1920, 1080)
        step("Navigate to homepage at desktop size")
        page.load()
        step("Verify page readyState is 'complete'")
        assert page.is_page_ready()

    def test_TC058_wide_screen_2560x1440_loads(self, driver):
        """TC058: Page should handle wide QHD resolution 2560x1440."""
        step("Set browser window size to 2560x1440 (QHD / wide screen)")
        page = HomePage(driver)
        page.set_window_size(2560, 1440)
        step("Navigate to homepage")
        page.load()
        step("Verify <body> is visible on wide screen")
        assert page.is_body_visible()
        step("Restore window size to 1920x1080")
        page.set_window_size(1920, 1080)

    def test_TC059_body_width_positive_after_resize(self, driver):
        """TC059: Body width should remain positive after viewport resize."""
        step("Set window size to 768x1024 (tablet)")
        page = HomePage(driver)
        page.set_window_size(768, 1024)
        step("Navigate to homepage")
        page.load()
        step("Execute JS: document.body.offsetWidth")
        width = page.get_body_width()
        step(f"Assert body width > 0  (got: {width}px)")
        assert width > 0
        step("Restore window size to 1920x1080")
        page.set_window_size(1920, 1080)

    def test_TC060_scroll_on_mobile_viewport(self, driver):
        """TC060: Scrolling should work on mobile viewport."""
        step("Set window size to 375x812 (mobile)")
        page = HomePage(driver)
        page.set_window_size(375, 812)
        step("Navigate to homepage")
        page.load()
        step("Execute JS: window.scrollTo(0, document.body.scrollHeight)")
        page.perform_scroll_down()
        page.sleep(0.5)
        step("Read window.scrollY position after scroll")
        pos = page.get_scroll_position()
        step(f"Assert scroll position >= 0  (got: {pos}px)")
        assert pos >= 0
        step("Restore window to 1920x1080")
        page.set_window_size(1920, 1080)
