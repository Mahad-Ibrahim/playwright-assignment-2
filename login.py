import json
import os

from locators import Locators

# load test data once when the module is imported
with open(os.path.join(os.path.dirname(__file__), "testdata.json")) as f:
    test_data = json.load(f)


class Login:
    def __init__(self, page):
        self.page = page
        self.username_field = page.get_by_role("textbox", name=Locators.USERNAME)
        self.password_field = page.get_by_role("textbox", name=Locators.PASSWORD)
        self.login_btn = page.get_by_role("button", name=Locators.LOGIN_BTN, exact=True)
        self.error_box = page.get_by_role("alert").filter(has_text=Locators.ERROR_HEADING)

    def go_to_site(self):
        self.page.goto(test_data["site_url"])

    def login_as(self, username, password):
        self.username_field.fill(username)
        self.password_field.fill(password)
        self.login_btn.click()

    def do_valid_login(self):
        self.login_as(test_data["username"], test_data["password"])

        title = self.page.inner_text(Locators.PAGE_TITLE)
        assert title == test_data["products_title"], f"expected products page, got title: {title}"
        self.page.screenshot(path="screenshots/login_success.png", full_page=True)

    def do_invalid_login(self):
        self.login_as(test_data["username"], test_data["wrong_password"])

        err = self.error_box.inner_text()
        assert err == test_data["error_text"], f"wrong error message: {err}"
        self.page.screenshot(path="screenshots/login_failed.png", full_page=True)
