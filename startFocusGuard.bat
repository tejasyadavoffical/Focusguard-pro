@echo off
title FocusGuard Pro
color 0A

cd /d "%~dp0"

echo ==============================
echo FOCUSGUARD PRO
echo ==============================
echo.

python focus.py

echo.
echo FocusGuard has closed.
pause

