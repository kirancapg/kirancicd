# SauceDemo Playwright Automation Test with Allure Reporting

This project contains Playwright automation tests for SauceDemo website using Python with Page Object Model and BDD framework, enhanced with **Allure reporting** for comprehensive test documentation.

## 🔧 Fixed Issues
- **Selector Issues**: Updated page objects with multiple fallback selectors for better reliability
- **Timeout Issues**: Added proper wait strategies and error handling
- **Page Navigation**: Improved navigation handling with network idle wait
- **Element Detection**: Enhanced element finding with multiple selector strategies

## 📊 Allure Reporting Features
- **Rich Test Reports**: Beautiful HTML reports with test steps, screenshots, and attachments
- **Test Categorization**: Features, stories, and severity levels
- **Screenshots**: Automatic screenshots on each step and failures
- **Environment Info**: Test environment details and configuration
- **Trends**: Historical test execution trends

## Project Structure
```
CICD/
├── features/                          # BDD feature files
│   └── saucedemo_product_verification.feature
├── pages/                             # Page Object Model classes
│   ├── __init__.py
│   ├── login_page.py                  # Enhanced with fallback selectors
│   └── inventory_page.py              # Enhanced with robust verification
├── tests/                             # Test files
│   ├── __init__.py
│   ├── test_saucedemo_bdd.py         # BDD test with Allure annotations
│   └── test_saucedemo_pom.py         # POM test with Allure annotations
├── allure-results/                    # Generated test results (auto-created)
├── allure-report/                     # Generated HTML reports (auto-created)
├── conftest.py                        # Pytest configuration
├── test_working.py                    # Direct API test with Allure
├── run_allure_tests.py               # Python script for Allure testing
├── run_tests_with_allure.bat         # Windows batch for Allure testing
├── generate_allure_report.bat        # Windows batch for report generation
├── environment.properties            # Allure environment configuration
├── requirements.txt                   # Updated with Allure dependencies
├── pytest.ini                        # Updated with Allure configuration
└── README.md
```

## Features Tested
- ✅ Login to SauceDemo website with valid credentials  
- ✅ Verification that "Sauce Labs Backpack" product is present in the inventory
- ✅ Robust element detection with multiple selector strategies
- ✅ Proper error handling and debugging screenshots
- ✅ **Rich Allure reporting with step-by-step documentation**

## Test Scenarios
1. **Navigate** to https://www.saucedemo.com/v1/
2. **Login** with username: "standard_user" and password: "secret_sauce"
3. **Assert** that "Sauce Labs Backpack" product is present in the inventory

## Installation

1. Install Python dependencies (including Allure):
```bash
pip install -r requirements.txt
```

2. Install Playwright browsers:
```bash
python -m playwright install
```

3. Install Allure CLI (for report generation):
```bash
# Using npm (requires Node.js)
npm install -g allure-commandline

# Or download from: https://github.com/allure-framework/allure2/releases
```

## Running Tests with Allure

### 🎯 Quick Start (Recommended)
```bash
# Python script (handles everything automatically)
python run_allure_tests.py

# Windows batch file
run_tests_with_allure.bat
```

### 📊 Step-by-Step Allure Workflow

#### 1. Run Tests and Generate Results
```bash
# Run all tests with Allure
python -m pytest tests/ --alluredir=allure-results

# Run specific test
python -m pytest test_working.py::test_saucedemo_product_verification --alluredir=allure-results
```

#### 2. Generate HTML Report
```bash
# Generate static HTML report
allure generate allure-results -o allure-report --clean

# Or serve report directly (opens browser)
allure serve allure-results
```

#### 3. View Report
```bash
# Open generated report
allure open allure-report

# Or open manually: allure-report/index.html
```

### 🔧 Individual Test Commands
```bash
# POM test with Allure
python -m pytest tests/test_saucedemo_pom.py::test_sauce_labs_backpack_manual -v --alluredir=allure-results

# BDD test with Allure  
python -m pytest tests/test_saucedemo_bdd.py -v --alluredir=allure-results

# Working test with Allure
python -m pytest test_working.py::test_saucedemo_product_verification -v --alluredir=allure-results
```

### 🌐 Advanced Options
```bash
# Run with visible browser + Allure
python -m pytest tests/ --headed --alluredir=allure-results

# Run with specific browser + Allure
python -m pytest tests/ --browser firefox --alluredir=allure-results

# Run with custom markers + Allure
python -m pytest tests/ -m smoke --alluredir=allure-results
python -m pytest tests/ -m critical --alluredir=allure-results
```

## 📋 Allure Report Features

### Test Organization
- **🎯 Features**: SauceDemo Product Verification, BDD Tests, Direct API Tests
- **📖 Stories**: Product Availability Check, Manual Browser Management, etc.
- **⚠️ Severity**: BLOCKER, CRITICAL, NORMAL based on test importance
- **🏷️ Tags**: smoke, regression, critical for test categorization

### Rich Documentation
- **📸 Screenshots**: Automatic screenshots at each test step
- **📝 Step Details**: Detailed step-by-step test execution
- **🔗 Attachments**: Error logs, HTML source, network logs
- **🌍 Environment**: Test environment information and configuration
- **📊 Trends**: Historical test execution data and trends

### Report Sections
1. **Overview**: Test execution summary and statistics
2. **Categories**: Failed tests categorized by error type
3. **Suites**: Test organization by test suites
4. **Graphs**: Visual representation of test results
5. **Timeline**: Test execution timeline
6. **Behaviors**: BDD features and scenarios
7. **Packages**: Test organization by packages

## 🛠️ Troubleshooting

### If tests fail:
1. Check that Playwright browsers are installed: `python -m playwright install`
2. Run the guaranteed working test: `python test_working.py`
3. Check debug screenshots in allure-results or test directory
4. Verify internet connection to access https://www.saucedemo.com/v1/

### If Allure report generation fails:
1. Install Allure CLI: `npm install -g allure-commandline`
2. Check Node.js installation: `node --version`
3. Verify allure-results directory has .json files
4. Try: `allure serve allure-results` instead of generate

### Enhanced Features:
- **Multiple Selector Strategies**: Each page object tries multiple selectors for better reliability
- **Robust Wait Strategies**: Proper waits for page loads and element visibility
- **Error Handling**: Comprehensive error handling with debugging screenshots
- **Fallback Methods**: If one approach fails, alternative methods are tried
- **Rich Reporting**: Comprehensive Allure reports with visual documentation

## Page Object Model Classes

### LoginPage (Enhanced with Allure)
- Methods: `navigate()`, `login(username, password)`
- Features: Multiple selector fallbacks, robust element detection, Allure step annotations
- Handles: Network wait, element visibility checks, automatic screenshots

### InventoryPage (Enhanced with Allure)  
- Methods: `is_product_present(product_name)`, `verify_product_exists(product_name)`
- Features: Multiple product detection strategies, debugging screenshots, Allure attachments
- Handles: Page load verification, robust product assertion, step-by-step documentation

## BDD Framework with Allure
- Uses pytest-bdd for behavior-driven development
- Feature files written in Gherkin syntax
- Enhanced step definitions with Allure annotations
- Comprehensive test scenarios with visual documentation
- Rich BDD reports in Allure with feature/scenario mapping
