from cart import Cart
from checkout import Checkout
from login import Login, test_data
from order_complete import OrderComplete
from products import Products


def test_buy_three_products(browser_page):
    login = Login(browser_page)
    login.go_to_site()
    login.login_as(test_data["username"], test_data["password"])

    products = Products(browser_page)
    for name in test_data["products"]:
        products.add_to_cart(name)
    assert products.items_in_cart() == str(len(test_data["products"]))

    products.go_to_cart()
    cart = Cart(browser_page)
    assert sorted(cart.item_names()) == sorted(test_data["products"])
    cart.checkout()

    checkout = Checkout(browser_page)
    checkout.fill_info(test_data["first_name"], test_data["last_name"], test_data["zip"])
    assert checkout.payment_info() == test_data["card"]
    checkout.finish()

    done = OrderComplete(browser_page)
    assert done.thank_you_text() == test_data["order_done_text"]
    done.take_screenshot()
