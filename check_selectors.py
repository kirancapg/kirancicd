import pytest
from playwright.sync_api import sync_playwright


def get_page_html():
    """Get the HTML content of the page to check element structure"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://www.saucedemo.com/v1/")
        
        # Get page HTML
        html_content = page.content()
        
        # Save to file for inspection
        with open("page_source.html", "w", encoding="utf-8") as f:
            f.write(html_content)
        
        print("Page HTML saved to page_source.html")
        
        # Look for specific elements
        print("\nLooking for login elements...")
        
        # Try different selectors for username
        username_selectors = [
            '[data-test="username"]',
            '#user-name',
            'input[placeholder*="Username"]',
            'input[name="user-name"]'
        ]
        
        for selector in username_selectors:
            try:
                element = page.locator(selector)
                if element.count() > 0:
                    print(f"✓ Username found with selector: {selector}")
                    break
            except Exception as e:
                print(f"✗ Username selector {selector} failed: {e}")
        
        # Try different selectors for password
        password_selectors = [
            '[data-test="password"]',
            '#password',
            'input[placeholder*="Password"]',
            'input[name="password"]'
        ]
        
        for selector in password_selectors:
            try:
                element = page.locator(selector)
                if element.count() > 0:
                    print(f"✓ Password found with selector: {selector}")
                    break
            except Exception as e:
                print(f"✗ Password selector {selector} failed: {e}")
        
        # Try different selectors for login button
        button_selectors = [
            '[data-test="login-button"]',
            '#login-button',
            'input[type="submit"]',
            'input[value*="LOGIN"]',
            'button:has-text("LOGIN")'
        ]
        
        for selector in button_selectors:
            try:
                element = page.locator(selector)
                if element.count() > 0:
                    print(f"✓ Login button found with selector: {selector}")
                    break
            except Exception as e:
                print(f"✗ Login button selector {selector} failed: {e}")
        
        browser.close()


if __name__ == "__main__":
    get_page_html()
