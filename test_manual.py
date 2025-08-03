import pytest
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_with_manual_browser():
    """Test with manual browser management to ensure it works"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            # Initialize page objects
            login_page = LoginPage(page)
            inventory_page = InventoryPage(page)
            
            print("Step 1: Navigating to login page...")
            login_page.navigate()
            print("✓ Navigation successful")
            
            print("Step 2: Logging in...")
            login_page.login("standard_user", "secret_sauce")
            print("✓ Login successful")
            
            print("Step 3: Verifying Sauce Labs Backpack product...")
            inventory_page.verify_product_exists("Sauce Labs Backpack")
            print("✓ Product verification successful")
            
            print("\n🎉 All tests passed!")
            
        except Exception as e:
            print(f"❌ Test failed: {e}")
            # Take screenshot for debugging
            page.screenshot(path="test_failure.png")
            raise
        finally:
            browser.close()


if __name__ == "__main__":
    test_with_manual_browser()
