from login import Login


def test_login_with_valid_user(browser_page):
    login = Login(browser_page)
    login.go_to_site()
    login.do_valid_login()


def test_login_with_wrong_password(browser_page):
    login = Login(browser_page)
    login.go_to_site()
    login.do_invalid_login()
