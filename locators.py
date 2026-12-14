class Locators:
    # most of these are accessible names, used with page.get_by_role(...)
    # the ones at the bottom have no usable role so they stay as css/xpath

    # login screen
    USERNAME = "Username"
    PASSWORD = "Password"
    LOGIN_BTN = "Login"
    ERROR_HEADING = "Epic sadface"

    # products
    ADD_TO_CART_BTN = "Add to cart"

    # cart
    CHECKOUT_BTN = "Checkout"

    # checkout info + overview
    FIRST_NAME = "First Name"
    LAST_NAME = "Last Name"
    ZIP = "Zip/Postal Code"
    CONTINUE_BTN = "Continue"
    FINISH_BTN = "Finish"

    # order complete
    THANK_YOU_HEADING = "Thank you"

    # no role for these (plain spans/divs, or a link with no href)
    PAGE_TITLE = "//span[@class='title']"
    PRODUCT_CARD = ".inventory_item"
    CART_LINK = ".shopping_cart_link"
    CART_BADGE = "//span[@class='shopping_cart_badge']"
    CART_ITEM = ".cart_item"
    CART_ITEM_NAME = ".inventory_item_name"
    CARD_INFO = "//div[contains(text(),'SauceCard #31337')]"
