from locators import Locators


class Checkout:
    """covers both checkout steps: your information + overview"""

    def __init__(self, page):
        self.page = page
        self.first_name = page.get_by_role("textbox", name=Locators.FIRST_NAME)
        self.last_name = page.get_by_role("textbox", name=Locators.LAST_NAME)
        self.zip_code = page.get_by_role("textbox", name=Locators.ZIP)
        self.continue_btn = page.get_by_role("button", name=Locators.CONTINUE_BTN)
        self.finish_btn = page.get_by_role("button", name=Locators.FINISH_BTN)

    def fill_info(self, first, last, zip_code):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.zip_code.fill(zip_code)
        self.continue_btn.click()

    def payment_info(self):
        return self.page.inner_text(Locators.CARD_INFO)

    def finish(self):
        self.finish_btn.click()
