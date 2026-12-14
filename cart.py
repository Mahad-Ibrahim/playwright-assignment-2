from locators import Locators


class Cart:
    def __init__(self, page):
        self.page = page
        self.items = page.locator(Locators.CART_ITEM)
        self.checkout_btn = page.get_by_role("button", name=Locators.CHECKOUT_BTN)

    def item_names(self):
        self.items.first.wait_for()
        return self.page.locator(Locators.CART_ITEM_NAME).all_inner_texts()

    def checkout(self):
        self.checkout_btn.click()
