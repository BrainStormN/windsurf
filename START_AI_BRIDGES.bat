@echo off
title 0CORE - ChatGPT and Copilot Bridge Launcher
echo.
echo ==========================================
echo     0CORE AI BRIDGES
echo     ChatGPT Desktop + GitHub Copilot
echo ==========================================
echo.
echo Starting AI service bridges...
echo.

REM Start ChatGPT Desktop Bridge
echo [1/3] Starting ChatGPT Desktop Bridge on port 5005...
start "ChatGPT Bridge" python chatgpt_desktop_bridge.py

timeout /t 2 >nul

REM Start GitHub Copilot Bridge  
echo [2/3] Starting GitHub Copilot Bridge on port 5006...
start "Copilot Bridge" python github_copilot_bridge.py

timeout /t 2 >nul

REM Start Unified Bridge
echo [3/3] Starting Unified AI Bridge on port 5007...
start "Unified AI Bridge" python unified_ai_bridge.py

echo.
echo All AI bridges launched!
echo.
echo Bridge Endpoints:
echo    ChatGPT Desktop:  http://localhost:5005
echo    GitHub Copilot:   http://localhost:5006  
echo    Unified Router:   http://localhost:5007
echo.
echo Your AI services are now connected to 0CORE!
echo.
echo Press any key to close this window (bridges keep running)...
pause >nul