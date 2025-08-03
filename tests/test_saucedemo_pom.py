import pytest
import allure
from playwright.sync_api import Page, sync_playwright
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@allure.feature("SauceDemo Product Verification")
@allure.story("Product Availability Check")
class TestSauceDemoProductVerification:
    """Test class for SauceDemo product verification using Page Object Model"""
    
    @allure.title("Verify Sauce Labs Backpack Product is Present")
    @allure.description("Test to verify that 'Sauce Labs Backpack' product is present after login")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.critical
    def test_sauce_labs_backpack_product_present(self, page: Page):
        """
        Test to verify that 'Sauce Labs Backpack' product is present after login
        
        Steps:
        1. Navigate to SauceDemo login page
        2. Login with standard_user credentials
        3. Verify that 'Sauce Labs Backpack' product is present in inventory
        """
        # Initialize page objects
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)
        
        with allure.step("Navigate to SauceDemo login page"):
            login_page.navigate()
            allure.attach(page.screenshot(), name="Login Page", attachment_type=allure.attachment_type.PNG)
        
        with allure.step("Login with valid credentials"):
            login_page.login("standard_user", "secret_sauce")
            allure.attach(page.screenshot(), name="After Login", attachment_type=allure.attachment_type.PNG)
        
        with allure.step("Verify Sauce Labs Backpack product is present"):
            inventory_page.verify_product_exists("Sauce Labs Backpack")
            allure.attach(page.screenshot(), name="Inventory Page", attachment_type=allure.attachment_type.PNG)


@allure.feature("SauceDemo Product Verification")
@allure.story("Manual Browser Management")
@allure.title("Verify Product with Manual Browser Setup")
@allure.description("Alternative test without pytest-playwright fixtures")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.regression
def test_sauce_labs_backpack_manual():
    """Manual test without pytest-playwright fixtures"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            # Initialize page objects
            login_page = LoginPage(page)
            inventory_page = InventoryPage(page)
            
            with allure.step("Navigate to login page"):
                login_page.navigate()
                allure.attach(page.screenshot(), name="Login Page - Manual", attachment_type=allure.attachment_type.PNG)
            
            with allure.step("Login with valid credentials"):  
                login_page.login("standard_user", "secret_sauce")
                allure.attach(page.screenshot(), name="After Login - Manual", attachment_type=allure.attachment_type.PNG)
            
            with allure.step("Verify Sauce Labs Backpack product is present"):
                inventory_page.verify_product_exists("Sauce Labs Backpack")
                allure.attach(page.screenshot(), name="Product Verified - Manual", attachment_type=allure.attachment_type.PNG)
            
        finally:
            browser.close()
