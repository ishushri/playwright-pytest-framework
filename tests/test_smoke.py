from playwright.sync_api import Page, expect


def test_saucedemo_home_page_title(page: Page) -> None:
    page.goto("https://www.saucedemo.com/")
    expect(page).to_have_title("Swag Labs")