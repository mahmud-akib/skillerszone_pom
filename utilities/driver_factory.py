"""
utilities/driver_factory.py
Windows 11 / Python 3.14 compatible WebDriver factory.

Fixes:
  - OSError [WinError 193]: wrong architecture chromedriver (win32 vs win64)
  - AttributeError: report.error (fixed in html_report_plugin.py)
"""

import os
import platform
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from config.config import (
    BROWSER, HEADLESS, IMPLICIT_WAIT,
    PAGE_LOAD_TIMEOUT, WINDOW_WIDTH, WINDOW_HEIGHT
)


def _chrome_options():
    options = webdriver.ChromeOptions()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument(f"--window-size={WINDOW_WIDTH},{WINDOW_HEIGHT}")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    return options


def _get_chrome_driver():
    options = _chrome_options()
    errors = []

    # ── Strategy 1: webdriver-manager with forced win64 ──────────────────────
    try:
        from webdriver_manager.chrome import ChromeDriverManager
        from webdriver_manager.core.os_manager import ChromeType

        driver_path = ChromeDriverManager().install()

        # Guard: win32 binary on a win64 machine causes WinError 193
        if platform.machine().endswith("64") and "chromedriver-win32" in driver_path:
            raise OSError(
                f"win32 chromedriver detected on 64-bit Windows.\n"
                f"Path: {driver_path}\n"
                f"Clearing cache and retrying with win64..."
            )

        service = ChromeService(executable_path=driver_path)
        driver = webdriver.Chrome(service=service, options=options)
        print(f"[DriverFactory] Chrome OK via webdriver-manager: {driver_path}")
        return driver

    except Exception as e1:
        errors.append(f"Strategy 1 (webdriver-manager): {e1}")
        print(f"[DriverFactory] {errors[-1]}")

        # Sub-strategy: clear cache and retry once
        try:
            cache_dir = os.path.join(os.environ.get("USERPROFILE", ""), ".wdm")
            if os.path.isdir(cache_dir):
                import shutil
                shutil.rmtree(cache_dir, ignore_errors=True)
                print(f"[DriverFactory] Cleared WDM cache: {cache_dir}")

            from webdriver_manager.chrome import ChromeDriverManager
            driver_path = ChromeDriverManager().install()
            service = ChromeService(executable_path=driver_path)
            driver = webdriver.Chrome(service=service, options=options)
            print(f"[DriverFactory] Chrome OK after cache clear: {driver_path}")
            return driver
        except Exception as e1b:
            errors.append(f"Strategy 1b (cache clear retry): {e1b}")
            print(f"[DriverFactory] {errors[-1]}")

    # ── Strategy 2: Selenium 4.6+ built-in driver manager ────────────────────
    try:
        service = ChromeService()
        driver = webdriver.Chrome(service=service, options=options)
        print("[DriverFactory] Chrome OK via Selenium built-in manager")
        return driver
    except Exception as e2:
        errors.append(f"Strategy 2 (Selenium built-in): {e2}")
        print(f"[DriverFactory] {errors[-1]}")

    # ── Strategy 3: chromedriver on PATH ─────────────────────────────────────
    try:
        driver = webdriver.Chrome(options=options)
        print("[DriverFactory] Chrome OK via PATH chromedriver")
        return driver
    except Exception as e3:
        errors.append(f"Strategy 3 (PATH): {e3}")

    raise RuntimeError(
        "\n\n" + "=" * 70 + "\n"
        "CHROME DRIVER FAILED – WINDOWS 11 FIX GUIDE\n"
        "=" * 70 + "\n\n"
        "QUICKEST FIX → Switch to Edge (pre-installed on Windows 11):\n"
        "  Open config/config.py and set:  BROWSER = 'edge'\n\n"
        "OR fix Chrome by running these commands in PyCharm terminal:\n"
        "  pip install --upgrade selenium webdriver-manager\n"
        "  python -c \"import shutil,os; shutil.rmtree(os.path.join(os.environ['USERPROFILE'],'.wdm'), True)\"\n\n"
        "All errors:\n  " + "\n  ".join(errors) + "\n"
        "=" * 70
    )


def _get_edge_driver():
    """Edge is pre-installed on Windows 11 — most reliable choice."""
    options = webdriver.EdgeOptions()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument(f"--window-size={WINDOW_WIDTH},{WINDOW_HEIGHT}")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    try:
        from webdriver_manager.microsoft import EdgeChromiumDriverManager
        service = EdgeService(executable_path=EdgeChromiumDriverManager().install())
        driver = webdriver.Edge(service=service, options=options)
        print("[DriverFactory] Edge OK via webdriver-manager")
        return driver
    except Exception as e1:
        print(f"[DriverFactory] Edge webdriver-manager failed: {e1}")
        try:
            driver = webdriver.Edge(options=options)
            print("[DriverFactory] Edge OK via Selenium built-in manager")
            return driver
        except Exception as e2:
            raise RuntimeError(f"Edge driver failed.\n  S1: {e1}\n  S2: {e2}") from e2


def _get_firefox_driver():
    options = webdriver.FirefoxOptions()
    if HEADLESS:
        options.add_argument("--headless")
    try:
        from webdriver_manager.firefox import GeckoDriverManager
        service = FirefoxService(executable_path=GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
        print("[DriverFactory] Firefox OK via webdriver-manager")
        return driver
    except Exception as e:
        raise RuntimeError(f"Firefox driver failed. Is Firefox installed?\nError: {e}") from e


class DriverFactory:

    @staticmethod
    def get_driver():
        browser = BROWSER.lower()

        if browser == "chrome":
            driver = _get_chrome_driver()
        elif browser == "edge":
            driver = _get_edge_driver()
        elif browser == "firefox":
            driver = _get_firefox_driver()
        else:
            raise ValueError(
                f"Unknown browser: '{BROWSER}'. "
                "Set BROWSER to 'chrome', 'edge', or 'firefox' in config/config.py"
            )

        driver.implicitly_wait(IMPLICIT_WAIT)
        driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
        driver.set_window_size(WINDOW_WIDTH, WINDOW_HEIGHT)
        return driver
