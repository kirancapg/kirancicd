from playwright.sync_api import Page, expect


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        
    def wait_for_page_load(self):
        """Wait for inventory page to load"""
        # Wait for inventory list to be visible
        inventory_selectors = [
            '.inventory_list',
            '#inventory_container',
            '[data-test="inventory-list"]'
        ]
        
        for selector in inventory_selectors:
            try:
                element = self.page.locator(selector)
                if element.count() > 0:
                    element.wait_for(state="visible", timeout=10000)
                    return
            except:
                continue
        
        # Fallback: wait for any product name
        self.page.wait_for_selector('.inventory_item_name', timeout=10000)
        
    def is_product_present(self, product_name: str) -> bool:
        """Check if a specific product is present in the inventory"""
        self.wait_for_page_load()
        
        # Try multiple selectors for product names
        selectors = [
            f'.inventory_item_name:has-text("{product_name}")',
            f'[data-test="inventory-item-name"]:has-text("{product_name}")',
            f'.inventory_item_label a:has-text("{product_name}")',
            f'*:has-text("{product_name}")'
        ]
        
        for selector in selectors:
            try:
                element = self.page.locator(selector)
                if element.count() > 0 and element.first.is_visible():
                    return True
            except:
                continue
        
        return False
        
    def verify_product_exists(self, product_name: str):
        """Verify that a specific product exists in the inventory"""
        self.wait_for_page_load()
        
        # Try multiple selectors for verification
        selectors = [
            f'.inventory_item_name:has-text("{product_name}")',
            f'[data-test="inventory-item-name"]:has-text("{product_name}")',
            f'.inventory_item_label a:has-text("{product_name}")',
            f'*:has-text("{product_name}")'
        ]
        
        found = False
        for selector in selectors:
            try:
                element = self.page.locator(selector)
                if element.count() > 0:
                    expect(element.first).to_be_visible()
                    found = True
                    break
            except:
                continue
        
        if not found:
            # Take a screenshot for debugging
            self.page.screenshot(path="inventory_page_debug.png")
            
            # Get all visible text for debugging
            all_text = self.page.inner_text('body')
            if product_name in all_text:
                print(f"Product '{product_name}' found in page text but not with selectors")
            else:
                print(f"Product '{product_name}' not found anywhere on the page")
            
            raise AssertionError(f"Product '{product_name}' not found in inventory")
