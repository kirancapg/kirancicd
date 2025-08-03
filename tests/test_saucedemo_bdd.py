import pytest
import allure
from pytest_bdd import scenarios, given, when, then
from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

# Load scenarios from feature file
scenarios('../features/saucedemo_product_verification.feature')


@pytest.fixture
def login_page(page: Page):
    """Create LoginPage instance"""
    return LoginPage(page)


@pytest.fixture
def inventory_page(page: Page):
    """Create InventoryPage instance"""
    return InventoryPage(page)


@allure.feature("SauceDemo BDD Tests")
@allure.story("Product Verification via BDD")
@given("I navigate to the SauceDemo login page")
def navigate_to_login_page(login_page: LoginPage):
    """Navigate to SauceDemo login page"""
    try:
        with allure.step("Navigate to SauceDemo login page"):
            login_page.navigate()
            allure.attach(login_page.page.screenshot(), name="BDD - Login Page", attachment_type=allure.attachment_type.PNG)
    except Exception as e:
        allure.attach(f"Navigation failed: {e}", name="Navigation Error", attachment_type=allure.attachment_type.TEXT)
        print(f"Navigation failed: {e}")
        raise


@when("I login with valid credentials")
def login_with_valid_credentials(login_page: LoginPage):
    """Login with standard user credentials"""
    try:
        with allure.step("Login with username: standard_user and password: secret_sauce"):
            login_page.login("standard_user", "secret_sauce")
            allure.attach(login_page.page.screenshot(), name="BDD - After Login", attachment_type=allure.attachment_type.PNG)
    except Exception as e:
        allure.attach(f"Login failed: {e}", name="Login Error", attachment_type=allure.attachment_type.TEXT)
        print(f"Login failed: {e}")
        raise


@then('I should see "Sauce Labs Backpack" product in the inventory')
def verify_sauce_labs_backpack_present(inventory_page: InventoryPage):
    """Verify that Sauce Labs Backpack product is present in inventory"""
    try:
        with allure.step('Verify "Sauce Labs Backpack" product is present'):
            inventory_page.verify_product_exists("Sauce Labs Backpack")
            allure.attach(inventory_page.page.screenshot(), name="BDD - Product Verified", attachment_type=allure.attachment_type.PNG)
    except Exception as e:
        allure.attach(f"Product verification failed: {e}", name="Verification Error", attachment_type=allure.attachment_type.TEXT)
        allure.attach(inventory_page.page.screenshot(), name="BDD - Verification Failed", attachment_type=allure.attachment_type.PNG)
        print(f"Product verification failed: {e}")
        raise
