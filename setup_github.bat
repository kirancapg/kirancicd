@echo off
echo ===============================================
echo   Git Setup and GitHub Integration
echo ===============================================

cd /d "%~dp0"

echo.
echo Step 1: Initialize Git repository...
git init

echo.
echo Step 2: Add all files to staging...
git add .

echo.
echo Step 3: Create initial commit...
git commit -m "Initial commit: SauceDemo Playwright automation with Jenkins pipeline"

echo.
echo Step 4: Add remote repository...
echo Please enter your GitHub repository URL (e.g., https://github.com/username/repo.git):
set /p REPO_URL="Repository URL: "

git remote add origin %REPO_URL%

echo.
echo Step 5: Push to GitHub...
git branch -M main
git push -u origin main

echo.
echo ===============================================
echo   GitHub Repository Setup Complete!
echo ===============================================
echo.
echo Next steps:
echo 1. Go to your GitHub repository
echo 2. Check that all files are uploaded
echo 3. Set up Jenkins pipeline using the Jenkinsfile
echo.
pause
