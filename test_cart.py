from playwright.sync_api import Page, expect
from login_page import LoginPage


def test_add_item_to_cart(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    page.click("#add-to-cart-sauce-labs-backpack")
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")
    page.click(".shopping_cart_link")
    expect(page.locator(".cart_item")).to_have_count(1)