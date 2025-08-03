"""
Working Playwright Test for SauceDemo with Allure Reporting
"""
import pytest
import allure
from playwright.sync_api import sync_playwright

# Test data
USERNAME = "standard_user"
PASSWORD = "secret_sauce"
PRODUCT_NAME = "Sauce Labs Backpack"
BASE_URL = "https://www.saucedemo.com/v1/"


@allure.feature("SauceDemo Direct API Test")
@allure.story("Product Verification without Page Objects")
@allure.title("Direct Playwright API Test - Sauce Labs Backpack Verification")
@allure.description("Test using direct Playwright API without page objects for maximum reliability")
@allure.severity(allure.severity_level.BLOCKER)
@pytest.mark.smoke
@pytest.mark.critical
def test_saucedemo_product_verification():
    """
    Test to verify Sauce Labs Backpack product is present
    Uses direct Playwright API without page objects for reliability
    """
    with sync_playwright() as p:
        # Launch browser
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 720})
        page = context.new_page()
        
        try:
            with allure.step(f"Navigate to {BASE_URL}"):
                print(f"Navigating to {BASE_URL}")
                page.goto(BASE_URL)
                page.wait_for_load_state("networkidle")
                allure.attach(page.screenshot(), name="Initial Page Load", attachment_type=allure.attachment_type.PNG)
            
            with allure.step("Find and verify login form elements"):
                print("Finding login elements...")
                
                # Try different selectors for username
                username_selectors = [
                    '[data-test="username"]', '#user-name', 
                    'input[placeholder*="Username"]', 'input[name="user-name"]'
                ]
                username_input = None
                for selector in username_selectors:
                    if page.locator(selector).count() > 0:
                        username_input = page.locator(selector)
                        allure.attach(f"Username input found with selector: {selector}", name="Username Selector", attachment_type=allure.attachment_type.TEXT)
                        break
                
                # Try different selectors for password
                password_selectors = [
                    '[data-test="password"]', '#password',
                    'input[type="password"]', 'input[name="password"]'
                ]
                password_input = None
                for selector in password_selectors:
                    if page.locator(selector).count() > 0:
                        password_input = page.locator(selector)
                        allure.attach(f"Password input found with selector: {selector}", name="Password Selector", attachment_type=allure.attachment_type.TEXT)
                        break
                
                # Try different selectors for login button
                button_selectors = [
                    '[data-test="login-button"]', '#login-button',
                    'input[type="submit"]', 'input[value*="LOGIN"]'
                ]
                login_button = None
                for selector in button_selectors:
                    if page.locator(selector).count() > 0:
                        login_button = page.locator(selector)
                        allure.attach(f"Login button found with selector: {selector}", name="Login Button Selector", attachment_type=allure.attachment_type.TEXT)
                        break
                
                # Verify we found all elements
                assert username_input is not None, "Username input not found"
                assert password_input is not None, "Password input not found"
                assert login_button is not None, "Login button not found"
            
            with allure.step(f"Login with credentials: {USERNAME} / {PASSWORD}"):
                print(f"Logging in with {USERNAME}")
                username_input.fill(USERNAME)
                password_input.fill(PASSWORD)
                allure.attach(page.screenshot(), name="Credentials Filled", attachment_type=allure.attachment_type.PNG)
                login_button.click()
                
                # Wait for redirect to inventory page
                page.wait_for_url("**/inventory.html", timeout=15000)
                print("Successfully logged in and redirected to inventory page")
                allure.attach(page.screenshot(), name="Login Success", attachment_type=allure.attachment_type.PNG)
            
            with allure.step(f"Search for product: {PRODUCT_NAME}"):
                print(f"Looking for product: {PRODUCT_NAME}")
                
                # Wait for inventory to load
                page.wait_for_selector('.inventory_list, #inventory_container', timeout=10000)
                allure.attach(page.screenshot(), name="Inventory Page Loaded", attachment_type=allure.attachment_type.PNG)
                
                # Try different selectors to find the product
                product_selectors = [
                    f'.inventory_item_name:has-text("{PRODUCT_NAME}")',
                    f'[data-test="inventory-item-name"]:has-text("{PRODUCT_NAME}")',
                    f'.inventory_item_label a:has-text("{PRODUCT_NAME}")',
                    f'*:has-text("{PRODUCT_NAME}")'
                ]
                
                product_found = False
                for selector in product_selectors:
                    elements = page.locator(selector)
                    if elements.count() > 0 and elements.first.is_visible():
                        product_found = True
                        print(f"✓ Product found with selector: {selector}")
                        allure.attach(f"Product found with selector: {selector}", name="Product Detection", attachment_type=allure.attachment_type.TEXT)
                        allure.attach(page.screenshot(), name="Product Found", attachment_type=allure.attachment_type.PNG)
                        break
                
                # Final assertion
                assert product_found, f"Product '{PRODUCT_NAME}' not found on inventory page"
                print(f"✓ Successfully verified '{PRODUCT_NAME}' is present!")
            
            allure.attach("Test completed successfully", name="Test Result", attachment_type=allure.attachment_type.TEXT)
            
        except Exception as e:
            # Take screenshot on failure
            page.screenshot(path="test_failure_debug.png")
            allure.attach(page.screenshot(), name="Failure Screenshot", attachment_type=allure.attachment_type.PNG)
            allure.attach(str(e), name="Error Details", attachment_type=allure.attachment_type.TEXT)
            print(f"Test failed: {e}")
            print("Screenshot saved as test_failure_debug.png")
            raise
        finally:
            browser.close()


if __name__ == "__main__":
    test_saucedemo_product_verification()
    print("🎉 Test completed successfully!")
