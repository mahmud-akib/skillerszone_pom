"""
utilities/screenshot_manager.py
Captures screenshots with names derived from the error / test context.
All screenshots are saved to screenshots/ folder inside the project.
"""

import os
import re
import time
import traceback
from datetime import datetime


SCREENSHOT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screenshots")


def _ensure_dir():
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)


def _sanitize(name: str) -> str:
    """Convert any string to a safe filename."""
    name = re.sub(r"[^\w\s\-]", "_", name)
    name = re.sub(r"\s+", "_", name).strip("_")
    return name[:120]  # Limit length


def _timestamp() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def _classify_error(exc: Exception) -> str:
    """
    Returns a human-readable error category name based on the exception type
    and message. This becomes the screenshot filename prefix.
    """
    exc_type = type(exc).__name__
    exc_msg = str(exc).lower()

    # Assertion failures – inspect message content
    if exc_type == "AssertionError":
        if "https" in exc_msg:
            return "ASSERT_HTTPS_PROTOCOL_FAILED"
        if "title" in exc_msg or "brand" in exc_msg:
            return "ASSERT_TITLE_MISMATCH"
        if "404" in exc_msg or "500" in exc_msg:
            return "ASSERT_HTTP_ERROR_ON_PAGE"
        if "url" in exc_msg or "skillerszone" in exc_msg:
            return "ASSERT_URL_MISMATCH"
        if "visible" in exc_msg or "display" in exc_msg:
            return "ASSERT_ELEMENT_NOT_VISIBLE"
        if "text" in exc_msg or "content" in exc_msg:
            return "ASSERT_TEXT_CONTENT_MISSING"
        if "width" in exc_msg or "height" in exc_msg:
            return "ASSERT_PAGE_DIMENSION_ZERO"
        if "scroll" in exc_msg:
            return "ASSERT_SCROLL_FAILED"
        if "link" in exc_msg or "href" in exc_msg:
            return "ASSERT_LINK_NOT_FOUND"
        if "image" in exc_msg or "img" in exc_msg or "src" in exc_msg:
            return "ASSERT_IMAGE_SRC_MISSING"
        if "nav" in exc_msg or "header" in exc_msg:
            return "ASSERT_NAV_ELEMENT_MISSING"
        if "logo" in exc_msg:
            return "ASSERT_LOGO_NOT_FOUND"
        if "email" in exc_msg or "password" in exc_msg or "login" in exc_msg:
            return "ASSERT_LOGIN_FORM_ELEMENT_MISSING"
        if "register" in exc_msg or "signup" in exc_msg:
            return "ASSERT_REGISTER_FORM_ELEMENT_MISSING"
        if "form" in exc_msg or "input" in exc_msg:
            return "ASSERT_FORM_INPUT_MISSING"
        if "ready" in exc_msg or "readystate" in exc_msg:
            return "ASSERT_PAGE_NOT_READY"
        if "contact" in exc_msg:
            return "ASSERT_CONTACT_FORM_ISSUE"
        if "search" in exc_msg:
            return "ASSERT_SEARCH_FAILED"
        return "ASSERT_UNEXPECTED_FAILURE"

    # Selenium exceptions
    if "NoSuchElementException" in exc_type:
        return "SELENIUM_ELEMENT_NOT_FOUND"
    if "TimeoutException" in exc_type:
        return "SELENIUM_TIMEOUT_WAITING_FOR_ELEMENT"
    if "ElementNotInteractableException" in exc_type:
        return "SELENIUM_ELEMENT_NOT_INTERACTABLE"
    if "ElementClickInterceptedException" in exc_type:
        return "SELENIUM_CLICK_INTERCEPTED"
    if "StaleElementReferenceException" in exc_type:
        return "SELENIUM_STALE_ELEMENT_REFERENCE"
    if "WebDriverException" in exc_type:
        return "SELENIUM_WEBDRIVER_ERROR"
    if "InvalidSelectorException" in exc_type:
        return "SELENIUM_INVALID_CSS_SELECTOR"
    if "NoSuchWindowException" in exc_type:
        return "SELENIUM_WINDOW_CLOSED"
    if "SessionNotCreatedException" in exc_type:
        return "SELENIUM_SESSION_NOT_CREATED"
    if "ConnectionRefusedError" in exc_type or "MaxRetryError" in exc_type:
        return "NETWORK_CONNECTION_REFUSED"

    # Generic Python errors
    if exc_type == "ValueError":
        return "PYTHON_VALUE_ERROR"
    if exc_type == "AttributeError":
        return "PYTHON_ATTRIBUTE_ERROR"
    if exc_type == "TypeError":
        return "PYTHON_TYPE_ERROR"
    if exc_type == "IndexError":
        return "PYTHON_INDEX_OUT_OF_RANGE"

    return f"UNKNOWN_{exc_type.upper()}"


def take_screenshot(driver, test_name: str, exc: Exception = None, step: str = None) -> str:
    """
    Capture a screenshot.

    Filename format:
        <ERROR_CATEGORY>__<test_name>__<step>__<timestamp>.png

    Returns the absolute path of the saved screenshot.
    """
    _ensure_dir()

    error_label = _classify_error(exc) if exc else "PASS_SCREENSHOT"
    safe_test   = _sanitize(test_name)
    safe_step   = _sanitize(step) if step else "no_step"
    ts          = _timestamp()

    filename = f"{error_label}__{safe_test}__{safe_step}__{ts}.png"
    filepath = os.path.join(SCREENSHOT_DIR, filename)

    try:
        driver.save_screenshot(filepath)
    except Exception as save_err:
        print(f"[ScreenshotManager] Could not save screenshot: {save_err}")
        return ""

    return filepath


def get_screenshots_dir() -> str:
    _ensure_dir()
    return SCREENSHOT_DIR
