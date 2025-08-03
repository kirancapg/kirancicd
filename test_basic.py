import pytest
from playwright.sync_api import sync_playwright


def test_basic_playwright():
    """Basic test to verify Playwright is working"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://www.saucedemo.com/v1/")
        
        # Verify the page loads
        assert page.title() != ""
        
        # Check if login elements are present
        username_input = page.locator('[data-test="username"]')
        password_input = page.locator('[data-test="password"]')
        login_button = page.locator('[data-test="login-button"]')
        
        assert username_input.is_visible()
        assert password_input.is_visible() 
        assert login_button.is_visible()
        
        # Login
        username_input.fill("standard_user")
        password_input.fill("secret_sauce")
        login_button.click()
        
        # Wait for page to load and check for product
        page.wait_for_selector('.inventory_list')
        
        # Check if Sauce Labs Backpack is present
        backpack_element = page.locator('.inventory_item_name:has-text("Sauce Labs Backpack")')
        assert backpack_element.is_visible(), "Sauce Labs Backpack product is not found"
        
        browser.close()


if __name__ == "__main__":
    test_basic_playwright()
    print("Test passed successfully!")
