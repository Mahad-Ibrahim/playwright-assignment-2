from locators import Locators


class OrderComplete:
    def __init__(self, page):
        self.page = page
        self.thank_you = page.get_by_role("heading", name=Locators.THANK_YOU_HEADING)

    def thank_you_text(self):
        return self.thank_you.inner_text()

    def take_screenshot(self):
        self.page.screenshot(path="screenshots/order_complete.png", full_page=True)
