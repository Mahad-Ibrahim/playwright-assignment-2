from locators import Locators


class Products:
    def __init__(self, page):
        self.page = page
        self.cart_link = page.locator(Locators.CART_LINK)
        self.cart_badge = page.locator(Locators.CART_BADGE)

    def add_to_cart(self, product_name):
        # every card has an "Add to cart" button, so narrow it down to the right card first
        card = self.page.locator(Locators.PRODUCT_CARD).filter(has_text=product_name)
        card.get_by_role("button", name=Locators.ADD_TO_CART_BTN).click()

    def items_in_cart(self):
        return self.cart_badge.inner_text()

    def go_to_cart(self):
        self.cart_link.click()
