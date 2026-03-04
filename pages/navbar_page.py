"""
NavBarPage – Page Object for site-wide navigation/header.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class NavBarPage(BasePage):

    # ── Locators ──────────────────────────────────────────────────────────────
    HEADER              = (By.TAG_NAME, "header")
    NAV                 = (By.TAG_NAME, "nav")
    LOGO_LINK           = (By.CSS_SELECTOR, "header a:first-child, .logo a, nav a.logo, a.navbar-brand")
    LOGO_IMG            = (By.CSS_SELECTOR, "header img, nav img, .logo img")
    ALL_NAV_LINKS       = (By.CSS_SELECTOR, "nav a, header a")
    HAMBURGER_MENU      = (By.CSS_SELECTOR, ".hamburger, .menu-toggle, .navbar-toggler, [class*='burger']")
    DROPDOWN_MENUS      = (By.CSS_SELECTOR, ".dropdown, .submenu, [class*='dropdown']")
    ACTIVE_NAV_LINK     = (By.CSS_SELECTOR, "nav a.active, nav a[aria-current='page']")

    def __init__(self, driver):
        super().__init__(driver)

    # ── Actions ───────────────────────────────────────────────────────────────

    def is_header_present(self):
        from selenium.webdriver.common.by import By
        headers = self.driver.find_elements(*self.HEADER)
        divs_as_header = self.driver.find_elements(By.CSS_SELECTOR, "[class*='header'], [id*='header']")
        return len(headers) > 0 or len(divs_as_header) > 0

    def get_nav_links(self):
        return self.driver.find_elements(*self.ALL_NAV_LINKS)

    def get_nav_link_count(self):
        return len(self.get_nav_links())

    def click_logo(self):
        try:
            self.click(self.LOGO_LINK)
        except Exception:
            pass

    def is_logo_image_present(self):
        logos = self.driver.find_elements(*self.LOGO_IMG)
        return len(logos) > 0

    def get_logo_src(self):
        logos = self.driver.find_elements(*self.LOGO_IMG)
        if logos:
            return logos[0].get_attribute("src")
        return None

    def hover_on_nav_link(self, index=0):
        links = self.get_nav_links()
        if links and index < len(links):
            self.actions.move_to_element(links[index]).perform()

    def get_all_nav_hrefs(self):
        links = self.get_nav_links()
        return [l.get_attribute("href") for l in links if l.get_attribute("href")]

    def is_hamburger_present(self):
        menus = self.driver.find_elements(*self.HAMBURGER_MENU)
        return len(menus) > 0

    def click_hamburger(self):
        try:
            self.click(self.HAMBURGER_MENU)
        except Exception:
            pass

    def get_active_link(self):
        return self.driver.find_elements(*self.ACTIVE_NAV_LINK)
