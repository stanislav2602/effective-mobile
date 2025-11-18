from playwright.sync_api import Page

class MainPage:
    def __init__(self, page: Page):
        self.page = page
        self.url = "https://effective-mobile.ru/"

    def goto(self):
        self.page.goto(self.url)
        self.page.wait_for_load_state('networkidle')

    def click_about(self):
        self.page.click("a[href='#about']")
        self.page.wait_for_url("**/#about")

    def click_contacts(self):
        self.page.click("a[href='#contact']")
        self.page.wait_for_url("**/#contact")

    def click_services(self):
        self.page.click("a[href='#services']")
        self.page.wait_for_url("**/#services")

    def get_current_url(self):
        return self.page.url

    def is_element_visible(self, selector):
        element = self.page.query_selector(selector)
        return element and element.is_visible()