import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def simple_test():
    print("🚀 Starting SauceDemo test...")
    
    with sync_playwright() as p:
        print("📱 Launching browser...")
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            # Initialize page objects
            login_page = LoginPage(page)
            inventory_page = InventoryPage(page)
            
            print("🌐 Step 1: Navigating to https://www.saucedemo.com/v1/")
            login_page.navigate()
            print("✅ Navigation successful")
            
            print("🔐 Step 2: Logging in with standard_user/secret_sauce")
            login_page.login("standard_user", "secret_sauce")
            print("✅ Login successful")
            
            print("🔍 Step 3: Checking for 'Sauce Labs Backpack' product")
            is_present = inventory_page.is_product_present("Sauce Labs Backpack")
            
            if is_present:
                print("✅ 'Sauce Labs Backpack' product found!")
                inventory_page.verify_product_exists("Sauce Labs Backpack")
                print("✅ Product assertion passed!")
            else:
                print("❌ 'Sauce Labs Backpack' product not found!")
                # Take screenshot for debugging
                page.screenshot(path="product_not_found.png")
                print("📸 Screenshot saved as 'product_not_found.png'")
                return False
            
            print("🎉 All tests passed successfully!")
            return True
            
        except Exception as e:
            print(f"❌ Test failed: {str(e)}")
            page.screenshot(path="test_error.png")
            print("📸 Error screenshot saved as 'test_error.png'")
            return False
        finally:
            browser.close()

if __name__ == "__main__":
    success = simple_test()
    sys.exit(0 if success else 1)
