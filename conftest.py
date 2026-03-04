"""
conftest.py – Shared pytest fixtures + screenshot/report wiring.
"""

import sys
import os

# Add project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pytest
from utilities.driver_factory import DriverFactory
from utilities.step_logger import clear_all
from config.config import BASE_URL

# Register the custom HTML report plugin (screenshots + steps)
pytest_plugins = ["utilities.html_report_plugin"]


# ── Fixtures ──────────────────────────────────────────────────────────────────

@pytest.fixture(scope="class")
def driver():
    """Class-scoped WebDriver – one browser instance per test class."""
    d = DriverFactory.get_driver()
    yield d
    d.quit()


@pytest.fixture(scope="function")
def fresh_driver():
    """Function-scoped WebDriver – fresh browser for each test."""
    d = DriverFactory.get_driver()
    yield d
    d.quit()


@pytest.fixture(scope="class", autouse=False)
def home_loaded(driver):
    """Navigates to homepage before tests in a class."""
    driver.get(BASE_URL)
    yield driver


# ── Session-level: clean up step log between sessions ────────────────────────

def pytest_sessionstart(session):
    clear_all()


# ── Configure pytest-html report title ───────────────────────────────────────

def pytest_html_report_title(report):
    report.title = "SkillersZone – Selenium POM Automation Report"


def pytest_configure(config):
    screenshots_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
    os.makedirs(screenshots_dir, exist_ok=True)
