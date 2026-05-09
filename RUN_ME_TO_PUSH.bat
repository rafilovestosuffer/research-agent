@echo off
REM Quick Push Script - Run this to push all files to GitHub
cd c:\Users\Rafi\Desktop\research-agent
git init
git config user.email "rafilovestosuffer@gmail.com"
git config user.name "Rafi Developer"
git add -A
git commit -m "feat: add complete Flask Finance Tracker application"
git remote add origin https://github.com/rafilovestosuffer/research-agent.git
git push -u origin master --force
echo Done!
pause