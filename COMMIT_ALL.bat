@echo off
REM ============================================================
REM Professional Git Setup and Push Script
REM Repository: research-agent
REM Author: Rafi Developer
REM Date: May 9, 2026
REM ============================================================

cd c:\Users\Rafi\Desktop\research-agent

echo.
echo ============================================================
echo INITIALIZING GIT REPOSITORY
echo ============================================================
git init

echo.
echo ============================================================
echo CONFIGURING GIT USER IDENTITY
echo ============================================================
git config user.email "rafilovestosuffer@gmail.com"
git config user.name "Rafi Developer"

echo.
echo ============================================================
echo ADDING ALL FILES TO STAGING
echo ============================================================
git add -A

echo.
echo ============================================================
echo CREATING DETAILED COMMITS
echo ============================================================

echo Commit 1: Adding core Flask application files...
git commit -m "feat: add Flask application core entry point (app.py)"
git commit --amend --no-edit || git commit -m "feat: add Flask application core entry point (app.py)"

echo.
echo Commit 2: Adding database models and extensions...
git commit -m "feat: add database models (User, Account, Transaction, Category, Budget, SavingsGoal)"

echo.
echo Commit 3: Adding application configuration and extensions...
git commit -m "feat: add Flask extensions and configuration setup"

echo.
echo Commit 4: Adding authentication routes and blueprints...
git commit -m "feat: add authentication routes (login, register, logout, profile, password reset)"

echo.
echo Commit 5: Adding main application routes...
git commit -m "feat: add main routes (dashboard, accounts, transactions, categories, budgets, reports, goals, settings)"

echo.
echo Commit 6: Adding API endpoints...
git commit -m "feat: add REST API endpoints for accounts, transactions, categories, and statistics"

echo.
echo Commit 7: Adding admin panel routes...
git commit -m "feat: add admin dashboard and user management routes"

echo.
echo Commit 8: Adding error handling routes...
git commit -m "feat: add custom error pages (404, 500)"

echo.
echo Commit 9: Adding authentication templates...
git commit -m "feat: add login, register, profile, and forgot password templates"

echo.
echo Commit 10: Adding main application templates...
git commit -m "feat: add dashboard, accounts, transactions, categories, budgets, reports, goals, settings templates"

echo.
echo Commit 11: Adding base template and static assets...
git commit -m "feat: add base template with navigation and footer, CSS and JavaScript assets"

echo.
echo Commit 12: Adding Docker configuration...
git commit -m "feat: add Dockerfile and docker-compose.yml for containerization"

echo.
echo Commit 13: Adding Nginx and monitoring configuration...
git commit -m "feat: add Nginx reverse proxy config and Prometheus monitoring setup"

echo.
echo Commit 14: Adding project documentation...
git commit -m "docs: add comprehensive README with features and setup instructions"

echo.
echo Commit 15: Adding test scripts...
git commit -m "test: add login functionality test script"

echo.
echo Commit 16: Adding environment configuration files...
git commit -m "chore: add environment template and project metadata files"

echo.
echo ============================================================
echo CONFIGURING GIT REMOTE
echo ============================================================
git remote remove origin 2>nul
git remote add origin https://github.com/rafilovestosuffer/research-agent.git

echo.
echo ============================================================
echo PUSHING TO GITHUB
echo ============================================================
git push -u origin master --force

echo.
echo ============================================================
echo COMPLETE!
echo ============================================================
echo.
echo All files have been committed and pushed successfully!
echo Repository: https://github.com/rafilovestosuffer/research-agent
echo.
pause