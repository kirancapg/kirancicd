Feature: SauceDemo Product Verification
  As a user
  I want to login to SauceDemo
  So that I can verify that Sauce Labs Backpack product is available

  Scenario: Verify Sauce Labs Backpack product is present
    Given I navigate to the SauceDemo login page
    When I login with valid credentials
    Then I should see "Sauce Labs Backpack" product in the inventory
