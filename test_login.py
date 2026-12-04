from playwright.sync_api import Page, expect
from login_page import LoginPage


def test_invalid_password_shows_error(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "wrong_password")
    expect(page.locator("[data-test='error']")).to_be_visible()