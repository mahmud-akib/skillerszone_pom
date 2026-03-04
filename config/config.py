"""
Configuration file for SkillersZone test suite.
"""

BASE_URL = "https://skillerszone.com"

# Browser Settings
BROWSER = "chrome"          # Options: chrome, firefox, edge
HEADLESS = False            # Set True to run without browser window
IMPLICIT_WAIT = 10          # seconds
EXPLICIT_WAIT = 15          # seconds
PAGE_LOAD_TIMEOUT = 30      # seconds

# Window Size
WINDOW_WIDTH = 1920
WINDOW_HEIGHT = 1080

# Test Data
VALID_EMAIL = "testuser@example.com"
VALID_PASSWORD = "Test@1234"
INVALID_EMAIL = "notanemail"
INVALID_PASSWORD = "wrongpass"

# Page URLs (relative paths)
URLS = {
    "home":           "/",
    "login":          "/login",
    "register":       "/register",
    "quiz":           "/quiz",
    "courses":        "/courses",
    "blog":           "/blog",
    "about":          "/about",
    "contact":        "/contact",
    "faq":            "/faq",
    "privacy_policy": "/privacy-policy",
}
