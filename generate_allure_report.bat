@echo off
echo ===============================================
echo   Generating Allure Report
echo ===============================================

cd /d "%~dp0"

if not exist allure-results (
    echo Error: allure-results directory not found!
    echo Please run tests first using: run_tests_with_allure.bat
    pause
    exit /b 1
)

echo.
echo Checking for Allure CLI...
allure --version >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo Allure CLI not found! Installing via npm...
    echo.
    npm install -g allure-commandline
    if %errorlevel% neq 0 (
        echo.
        echo Failed to install Allure CLI via npm.
        echo Please install manually:
        echo   1. Install Node.js from https://nodejs.org/
        echo   2. Run: npm install -g allure-commandline
        echo   3. Or download from: https://github.com/allure-framework/allure2/releases
        echo.
        pause
        exit /b 1
    )
)

echo.
echo Generating Allure report...
allure generate allure-results -o allure-report --clean

if %errorlevel% equ 0 (
    echo.
    echo ===============================================
    echo   Allure Report Generated Successfully!
    echo   Location: allure-report/index.html
    echo ===============================================
    echo.
    echo Opening report in browser...
    allure open allure-report
) else (
    echo.
    echo Failed to generate Allure report.
    echo Please check the allure-results directory.
)

pause
