"""
BasePage – parent class for all Page Objects.
Every public method logs a step via StepLogger so the HTML report
shows exactly what happened before any failure.
"""

import os
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import (
    TimeoutException, NoSuchElementException, ElementNotInteractableException
)
from config.config import EXPLICIT_WAIT, BASE_URL
from utilities.step_logger import log_step


class BasePage:

    def __init__(self, driver):
        self.driver  = driver
        self.wait    = WebDriverWait(driver, EXPLICIT_WAIT)
        self.actions = ActionChains(driver)

    # ── Internal step helper ─────────────────────────────────────────────────

    def _step(self, message: str):
        """Log a step against the currently running pytest test node."""
        test_id = os.environ.get("PYTEST_CURRENT_TEST", "unknown").split(" ")[0]
        log_step(test_id, message)

    # ── Navigation ────────────────────────────────────────────────────────────

    def open(self, path="/"):
        self._step(f"Navigate to URL: {BASE_URL}{path}")
        self.driver.get(BASE_URL + path)

    def get_current_url(self):
        url = self.driver.current_url
        self._step(f"Get current URL -> {url}")
        return url

    def get_title(self):
        title = self.driver.title
        self._step(f"Get page title -> '{title}'")
        return title

    def refresh(self):
        self._step("Refresh the page")
        self.driver.refresh()

    def go_back(self):
        self._step("Click browser Back button")
        self.driver.back()

    def go_forward(self):
        self._step("Click browser Forward button")
        self.driver.forward()

    # ── Wait helpers ──────────────────────────────────────────────────────────

    def wait_for_element(self, locator):
        self._step(f"Wait for element present: {locator[1]}")
        return self.wait.until(EC.presence_of_element_located(locator))

    def wait_for_visible(self, locator):
        self._step(f"Wait for element visible: {locator[1]}")
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_clickable(self, locator):
        self._step(f"Wait for element clickable: {locator[1]}")
        return self.wait.until(EC.element_to_be_clickable(locator))

    def is_element_present(self, locator):
        try:
            self.wait_for_element(locator)
            self._step(f"Element present check -> FOUND: {locator[1]}")
            return True
        except (TimeoutException, NoSuchElementException):
            self._step(f"Element present check -> NOT FOUND: {locator[1]}")
            return False

    def is_element_visible(self, locator):
        try:
            self.wait_for_visible(locator)
            self._step(f"Element visible check -> VISIBLE: {locator[1]}")
            return True
        except (TimeoutException, NoSuchElementException):
            self._step(f"Element visible check -> NOT VISIBLE: {locator[1]}")
            return False

    # ── Element actions ───────────────────────────────────────────────────────

    def click(self, locator):
        self._step(f"Click element: {locator[1]}")
        self.wait_for_clickable(locator).click()

    def type_text(self, locator, text):
        self._step(f"Type '{text}' into element: {locator[1]}")
        element = self.wait_for_visible(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        text = self.wait_for_visible(locator).text
        self._step(f"Read text from {locator[1]} -> '{text[:60]}'")
        return text

    def get_attribute(self, locator, attr):
        val = self.wait_for_element(locator).get_attribute(attr)
        self._step(f"Get attribute '{attr}' from {locator[1]} -> '{val}'")
        return val

    def clear_field(self, locator):
        self._step(f"Clear field: {locator[1]}")
        self.wait_for_visible(locator).clear()

    def press_enter(self, locator):
        self._step(f"Press ENTER on element: {locator[1]}")
        self.wait_for_visible(locator).send_keys(Keys.RETURN)

    def hover(self, locator):
        self._step(f"Hover over element: {locator[1]}")
        element = self.wait_for_visible(locator)
        self.actions.move_to_element(element).perform()

    def scroll_to_element(self, locator):
        self._step(f"Scroll to element: {locator[1]}")
        element = self.wait_for_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def scroll_to_top(self):
        self._step("Scroll to top of page (scrollTo 0,0)")
        self.driver.execute_script("window.scrollTo(0, 0);")

    def scroll_to_bottom(self):
        self._step("Scroll to bottom of page (scrollTo 0, scrollHeight)")
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def scroll_by(self, x=0, y=300):
        self._step(f"Scroll by x={x}, y={y}")
        self.driver.execute_script(f"window.scrollBy({x}, {y});")

    # ── Page state ────────────────────────────────────────────────────────────

    def get_page_source(self):
        self._step("Retrieve full page HTML source")
        return self.driver.page_source

    def get_body_text(self):
        from selenium.webdriver.common.by import By
        text = self.driver.find_element(By.TAG_NAME, "body").text
        self._step(f"Read body text (first 80 chars): '{text[:80]}'")
        return text

    def is_page_ready(self):
        state = self.driver.execute_script("return document.readyState")
        self._step(f"Check document.readyState -> '{state}'")
        return state == "complete"

    def get_scroll_position(self):
        pos = self.driver.execute_script("return window.scrollY")
        self._step(f"Get scroll Y position -> {pos}px")
        return pos

    def get_all_links(self):
        from selenium.webdriver.common.by import By
        links = self.driver.find_elements(By.TAG_NAME, "a")
        self._step(f"Find all <a> tags -> {len(links)} found")
        return links

    def get_all_images(self):
        from selenium.webdriver.common.by import By
        imgs = self.driver.find_elements(By.TAG_NAME, "img")
        self._step(f"Find all <img> tags -> {len(imgs)} found")
        return imgs

    def get_all_inputs(self):
        from selenium.webdriver.common.by import By
        inputs = self.driver.find_elements(By.TAG_NAME, "input")
        self._step(f"Find all <input> tags -> {len(inputs)} found")
        return inputs

    def set_window_size(self, width, height):
        self._step(f"Set window size to {width}x{height}")
        self.driver.set_window_size(width, height)

    def sleep(self, seconds=1):
        self._step(f"Explicit sleep: {seconds}s")
        time.sleep(seconds)
