from playwright.sync_api import Page, expect


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        # Try multiple selectors for compatibility
        self.username_input = None
        self.password_input = None
        self.login_button = None
        
    def navigate(self):
        """Navigate to the SauceDemo login page"""
        self.page.goto("https://www.saucedemo.com/v1/")
        self.page.wait_for_load_state("networkidle")
        
    def _get_username_input(self):
        """Get username input with fallback selectors"""
        selectors = [
            '[data-test="username"]',
            '#user-name',
            'input[placeholder*="Username"]',
            'input[name="user-name"]',
            '.form_input:first-child'
        ]
        
        for selector in selectors:
            element = self.page.locator(selector)
            if element.count() > 0:
                return element
        raise Exception("Could not find username input")
    
    def _get_password_input(self):
        """Get password input with fallback selectors"""
        selectors = [
            '[data-test="password"]',
            '#password',
            'input[placeholder*="Password"]',
            'input[name="password"]',
            'input[type="password"]'
        ]
        
        for selector in selectors:
            element = self.page.locator(selector)
            if element.count() > 0:
                return element
        raise Exception("Could not find password input")
    
    def _get_login_button(self):
        """Get login button with fallback selectors"""
        selectors = [
            '[data-test="login-button"]',
            '#login-button',
            'input[type="submit"]',
            'input[value*="LOGIN"]',
            'button:has-text("LOGIN")',
            '.btn_action'
        ]
        
        for selector in selectors:
            element = self.page.locator(selector)
            if element.count() > 0:
                return element
        raise Exception("Could not find login button")
        
    def login(self, username: str, password: str):
        """Login with provided credentials"""
        # Get elements dynamically
        username_input = self._get_username_input()
        password_input = self._get_password_input()
        login_button = self._get_login_button()
        
        # Wait for elements to be visible
        username_input.wait_for(state="visible")
        password_input.wait_for(state="visible")
        login_button.wait_for(state="visible")
        
        # Fill credentials
        username_input.fill(username)
        password_input.fill(password)
        
        # Click login
        login_button.click()
        
        # Wait for navigation
        self.page.wait_for_url("**/inventory.html", timeout=10000)
