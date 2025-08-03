@echo off
echo ===============================================
echo   SauceDemo Allure Report Server
echo ===============================================

cd /d "%~dp0"

echo.
echo Starting Python-based HTTP server for Allure report...
echo This will open the report in your browser at http://localhost:8080
echo.
echo Press Ctrl+C to stop the server when done viewing the report.
echo.

python serve_allure_report.py 8080

pause
