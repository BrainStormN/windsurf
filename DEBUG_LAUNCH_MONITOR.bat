@echo off
title 0CORE Overnight Monitor - DEBUG MODE
echo.
echo ==========================================
echo     0CORE OVERNIGHT MONITOR
echo     DEBUG MODE - Showing All Errors
echo ==========================================
echo.
echo Checking Python installation...
python --version
echo.
echo Current directory: %~dp0
echo.
echo Checking if monitor file exists...
dir "%~dp0\0CORE_Overnight_Monitor.py"
echo.
echo ==========================================
echo Attempting to launch monitor...
echo ==========================================
echo.
python "%~dp0\0CORE_Overnight_Monitor.py"
echo.
echo ==========================================
echo If you see an error above, that's the problem
echo ==========================================
echo.
pause
