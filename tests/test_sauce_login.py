from pages.login_page import LoginPage


def test_sauce_login(page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("standard_user","secret_sauce")

    page.get_by_text("Products").wait_for()
    assert page.url.endswith("/inventory.html")

def test_sauce_login_error(page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("standard_user","wrong_password")
    assert login_page.error.is_visible()
