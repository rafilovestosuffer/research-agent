@echo off
REM ============================================================
REM PUSH TO GITHUB - Run this batch file
REM ============================================================
cd c:\Users\Rafi\Desktop\research-agent

REM Initialize git repository
git init

REM Configure git user
git config user.email "rafilovestosuffer@gmail.com"
git config user.name "Rafi Developer"

REM Add all files
git add -A

REM Commit all files
git commit -m "feat: add complete Flask Finance Tracker web application with authentication, dashboard, accounts, transactions, categories, budgets, reports, goals, and admin panel"

REM Set remote origin
git remote add origin https://github.com/rafilovestosuffer/research-agent.git

REM Push to GitHub
git push -u origin master --force

echo.
echo ============================================================
echo SUCCESS! All files pushed to GitHub!
echo ============================================================
pause