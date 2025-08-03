@echo off
echo ===============================================
echo   SauceDemo Playwright Test Runner
echo ===============================================

cd /d "%~dp0"

echo.
echo Running Page Object Model Test...
python -m pytest tests/test_saucedemo_pom.py::test_sauce_labs_backpack_manual -v

echo.
echo Running BDD Test...
python -m pytest tests/test_saucedemo_bdd.py -v

echo.
echo Running Working Test...
python test_working.py

echo.
echo ===============================================
echo   Test Execution Complete
echo ===============================================
pause
