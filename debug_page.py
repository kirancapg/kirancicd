import pytest
from playwright.sync_api import sync_playwright


def debug_page_elements():
    """Debug script to check the actual elements on the SauceDemo page"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # Use headless=False to see the browser
        page = browser.new_page()
        page.goto("https://www.saucedemo.com/v1/")
        
        print("Page loaded. Title:", page.title())
        
        # Take a screenshot for debugging
        page.screenshot(path="debug_page.png")
        
        # Check all input elements
        inputs = page.locator('input').all()
        print(f"\nFound {len(inputs)} input elements:")
        for i, input_elem in enumerate(inputs):
            try:
                placeholder = input_elem.get_attribute('placeholder') or ''
                data_test = input_elem.get_attribute('data-test') or ''
                input_type = input_elem.get_attribute('type') or ''
                input_id = input_elem.get_attribute('id') or ''
                print(f"  Input {i}: type='{input_type}', id='{input_id}', data-test='{data_test}', placeholder='{placeholder}'")
            except Exception as e:
                print(f"  Input {i}: Error getting attributes - {e}")
        
        # Check all button elements
        buttons = page.locator('input[type="submit"], button').all()
        print(f"\nFound {len(buttons)} button elements:")
        for i, button in enumerate(buttons):
            try:
                value = button.get_attribute('value') or ''
                data_test = button.get_attribute('data-test') or ''
                button_id = button.get_attribute('id') or ''
                text = button.inner_text() if button.inner_text() else ''
                print(f"  Button {i}: id='{button_id}', data-test='{data_test}', value='{value}', text='{text}'")
            except Exception as e:
                print(f"  Button {i}: Error getting attributes - {e}")
        
        # Wait a bit to see the page
        page.wait_for_timeout(3000)
        browser.close()


if __name__ == "__main__":
    debug_page_elements()
