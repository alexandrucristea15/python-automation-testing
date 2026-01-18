def test_sauce_login(page):
    page.goto("https://www.saucedemo.com")

    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()

    page.get_by_text("Products").wait_for()
    assert page.url.endswith("/inventory.html")

    page.get_by_text("Add to cart").first.click()
    cart_badge = page.locator(".shopping_cart_badge")
    assert cart_badge.text_content() == "1"
