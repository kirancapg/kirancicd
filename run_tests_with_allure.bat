@echo off
echo ===============================================
echo   SauceDemo Tests with Allure Reporting
echo ===============================================

cd /d "%~dp0"

REM Clean previous results
if exist allure-results rmdir /s /q allure-results
if exist allure-report rmdir /s /q allure-report

echo.
echo Creating allure-results directory...
mkdir allure-results

echo.
echo Copying environment file...
copy environment.properties allure-results\

echo.
echo Running POM Test with Allure...
python -m pytest tests/test_saucedemo_pom.py::test_sauce_labs_backpack_manual -v --alluredir=allure-results

echo.
echo Running BDD Test with Allure...
python -m pytest tests/test_saucedemo_bdd.py -v --alluredir=allure-results

echo.
echo Running Working Test with Allure...
python -m pytest test_working.py::test_saucedemo_product_verification -v --alluredir=allure-results

echo.
echo ===============================================
echo   Test Execution Complete
echo   Results saved in: allure-results/
echo ===============================================

echo.
echo To generate Allure report, run:
echo   allure serve allure-results
echo.
echo Or install Allure CLI first:
echo   npm install -g allure-commandline
echo.
pause
