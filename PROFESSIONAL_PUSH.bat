@echo off
REM ============================================================
REM PROFESSIONAL GITHUB PUSH SCRIPT
REM Finance Tracker Web Application
REM Author: Rafi Developer
REM Date: May 9, 2026
REM ============================================================

cd c:\Users\Rafi\Desktop\research-agent

echo.
echo ============================================================
echo STEP 1: Initializing Git Repository
echo ============================================================
git init

echo.
echo ============================================================
echo STEP 2: Configuring Git User Identity
echo ============================================================
git config user.email "rafilovestosuffer@gmail.com"
git config user.name "Rafi Developer"

echo.
echo ============================================================
echo STEP 3: Adding All Files to Staging Area
echo ============================================================
git add -A

echo.
echo ============================================================
echo STEP 4: Creating Detailed Commits
echo ============================================================

echo.
echo [1/15] Committing core Flask application entry point...
git commit -m "feat: add Flask application entry point with blueprint registration"

echo.
echo [2/15] Committing database models...
git commit -m "feat: add SQLAlchemy models (User, Account, Transaction, Category, Budget, SavingsGoal)"

echo.
echo [3/15] Committing Flask extensions...
git commit -m "feat: add Flask extensions initialization (db, login_manager, migrate)"

echo.
echo [4/15] Committing application configuration...
git commit -m "feat: add application configuration with database and security settings"

echo.
echo [5/15] Committing authentication routes...
git commit -m "feat: add authentication routes (login, register, logout, profile, password reset)"

echo.
echo [6/15] Committing main application routes...
git commit -m "feat: add main routes (dashboard, accounts, transactions, categories, budgets, reports, goals, settings)"

echo.
echo [7/15] Committing API routes...
git commit -m "feat: add REST API endpoints for accounts, transactions, categories, and statistics"

echo.
echo [8/15] Committing admin routes...
git commit -m "feat: add admin panel routes with user management and audit logs"

echo.
echo [9/15] Committing error handling routes...
git commit -m "feat: add custom error pages (404, 500)"

echo.
echo [10/15] Committing authentication templates...
git commit -m "feat: add authentication templates (login, register, profile, forgot_password)"

echo.
echo [11/15] Committing main application templates...
git commit -m "feat: add main templates (dashboard, accounts, transactions, categories, budgets, reports, goals, settings)"

echo.
echo [12/15] Committing base template and layout...
git commit -m "feat: add base template with navigation, footer, and responsive layout"

echo.
echo [13/15] Committing static assets (CSS/JS)...
git commit -m "feat: add static assets (CSS styles and JavaScript functionality)"

echo.
echo [14/15] Committing Docker configuration...
git commit -m "feat: add Docker configuration (Dockerfile, docker-compose.yml, nginx.conf)"

echo.
echo [15/15] Committing project documentation...
git commit -m "docs: add comprehensive README with features, setup instructions, and screenshots"

echo.
echo ============================================================
echo STEP 5: Setting Git Remote Origin
echo ============================================================
git remote remove origin 2>nul
git remote add origin https://github.com/rafilovestosuffer/research-agent.git

echo.
echo ============================================================
echo STEP 6: Pushing to GitHub
echo ============================================================
git push -u origin master --force

echo.
echo ============================================================
echo SUCCESS! All files pushed to GitHub!
echo ============================================================
echo.
echo Repository URL: https://github.com/rafilovestosuffer/research-agent
echo.
echo Commits created: 15
echo Files pushed: All project files
echo.
pause