"""
HomePage – Page Object for https://skillerszone.com/
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):

    # ── Locators ──────────────────────────────────────────────────────────────
    BODY            = (By.TAG_NAME, "body")
    HEADING_ANY     = (By.CSS_SELECTOR, "h1, h2, h3")
    LOGO            = (By.CSS_SELECTOR, ".logo, header img, nav img, a img")
    NAV_LINKS       = (By.CSS_SELECTOR, "nav a, header a")
    FOOTER          = (By.TAG_NAME, "footer")
    IMAGES          = (By.TAG_NAME, "img")
    BUTTONS         = (By.TAG_NAME, "button")
    ALL_LINKS       = (By.TAG_NAME, "a")
    META_DESC       = (By.CSS_SELECTOR, "meta[name='description']")
    VIEWPORT_META   = (By.CSS_SELECTOR, "meta[name='viewport']")
    STYLESHEETS     = (By.CSS_SELECTOR, "link[rel='stylesheet']")
    FAVICON         = (By.CSS_SELECTOR, "link[rel*='icon']")
    SEARCH_INPUT    = (By.CSS_SELECTOR, "input[type='search'], input[type='text'], input[placeholder]")
    SECTIONS        = (By.TAG_NAME, "section")
    DIVS            = (By.TAG_NAME, "div")

    def __init__(self, driver):
        super().__init__(driver)

    # ── Actions ───────────────────────────────────────────────────────────────

    def load(self):
        self.open("/")
        return self

    def get_page_title(self):
        return self.get_title()

    def get_current_page_url(self):
        return self.get_current_url()

    def is_body_visible(self):
        return self.is_element_visible(self.BODY)

    def get_body_content(self):
        return self.get_body_text()

    def get_headings(self):
        from selenium.webdriver.common.by import By
        return self.driver.find_elements(*self.HEADING_ANY)

    def get_images(self):
        return self.get_all_images()

    def get_nav_links(self):
        from selenium.webdriver.common.by import By
        return self.driver.find_elements(*self.NAV_LINKS)

    def get_all_page_links(self):
        return self.get_all_links()

    def get_footer(self):
        from selenium.webdriver.common.by import By
        return self.driver.find_elements(*self.FOOTER)

    def get_buttons(self):
        from selenium.webdriver.common.by import By
        return self.driver.find_elements(*self.BUTTONS)

    def get_stylesheets(self):
        from selenium.webdriver.common.by import By
        return self.driver.find_elements(*self.STYLESHEETS)

    def get_favicon(self):
        from selenium.webdriver.common.by import By
        return self.driver.find_elements(*self.FAVICON)

    def perform_scroll_down(self):
        self.scroll_to_bottom()
        return self

    def perform_scroll_up(self):
        self.scroll_to_top()
        return self

    def is_https(self):
        return self.get_current_url().startswith("https://")

    def get_images_with_src(self):
        imgs = self.get_all_images()
        return [img for img in imgs if img.get_attribute("src")]

    def get_links_with_href(self):
        links = self.get_all_links()
        return [l for l in links if l.get_attribute("href")]

    def get_social_links(self):
        links = self.get_all_links()
        social_domains = ["facebook", "twitter", "linkedin", "instagram", "youtube", "tiktok"]
        return [l for l in links if any(s in (l.get_attribute("href") or "") for s in social_domains)]

    def get_body_width(self):
        return self.driver.execute_script("return document.body.offsetWidth")

    def get_body_height(self):
        return self.driver.execute_script("return document.body.scrollHeight")
