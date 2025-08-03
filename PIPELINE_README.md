# SauceDemo Playwright Automation - CI/CD Pipeline

## 🚀 Automated Testing with Playwright + Jenkins + GitHub

This project demonstrates automated end-to-end testing using Playwright, Python, and Jenkins CI/CD pipeline with Allure reporting.

### 🎯 Features
- **Page Object Model** design pattern
- **BDD Framework** with Gherkin syntax  
- **Allure Reporting** with rich test documentation
- **Jenkins CI/CD** pipeline automation
- **GitHub Integration** for version control
- **Multi-browser testing** support
- **Screenshot capture** on failures
- **Email notifications** on build completion

### 🛠️ Technology Stack
- **Playwright** - Browser automation
- **Python 3.13** - Programming language
- **Pytest** - Testing framework
- **Pytest-BDD** - Behavior-driven development
- **Allure** - Test reporting
- **Jenkins** - CI/CD automation
- **GitHub** - Source code management

### 📋 Test Scenarios
1. Navigate to https://www.saucedemo.com/v1/
2. Login with credentials (standard_user/secret_sauce)
3. Verify "Sauce Labs Backpack" product is present

### 🔧 CI/CD Pipeline Stages
1. **Checkout** - Pull latest code from GitHub
2. **Setup Environment** - Install Python dependencies and Playwright browsers
3. **Run Tests** - Execute all test suites with Allure reporting
4. **Generate Reports** - Create Allure HTML reports
5. **Archive Artifacts** - Store test results and reports
6. **Notifications** - Send email alerts on success/failure

### 📊 Reports Generated
- **Allure Reports** - Rich HTML test reports with screenshots
- **JUnit Reports** - XML test results for Jenkins
- **Console Logs** - Detailed execution logs
- **Screenshots** - Visual evidence of test execution

### 🚀 Getting Started

#### Prerequisites
- Python 3.13+
- Git
- Jenkins (with required plugins)
- Node.js (for Allure CLI - optional)

#### Local Setup
```bash
git clone <your-repository-url>
cd CICD
pip install -r requirements.txt
python -m playwright install
```

#### Run Tests Locally
```bash
# Run all tests with Allure
python -m pytest tests/ --alluredir=allure-results

# Generate and view report
allure serve allure-results
```

### 🔧 Jenkins Setup Required
- Allure Plugin
- Python Plugin  
- GitHub Plugin
- Email Extension Plugin
- Pipeline Plugin

### 📧 Notifications
- Email alerts on build success/failure
- Slack integration (optional)
- GitHub status checks
