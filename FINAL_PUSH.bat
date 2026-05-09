@echo off
REM ============================================================
REM GITHUB PUSH SCRIPT
REM Run this file to push ALL files to GitHub
REM ============================================================

cd c:\Users\Rafi\Desktop\research-agent
git init
git config user.email "rafilovestosuffer@gmail.com"
git config user.name "Rafi Developer"
git add -A
git commit -m "feat: add complete Flask Finance Tracker web application with authentication, dashboard, accounts, transactions, categories, budgets, reports, goals, and admin panel"
git remote add origin https://github.com/rafilovestosuffer/research-agent.git
git push -u origin master --force
echo SUCCESS - All files pushed!
pause