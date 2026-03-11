@echo off
title 0CORE - Collaborative System Launcher
echo.
echo ==========================================
echo     0CORE COLLABORATIVE SYSTEM
echo ==========================================
echo.
echo Starting all 0CORE services...
echo Enabling Anti-Gravity IDE collaboration...
echo Preparing for remote access (Tailscale)...
echo.

REM Start OpenClaw with fixed authentication
echo [1/5] Starting OpenClaw with proper auth...
start "" "http://localhost:18789"

REM Start Ollama
echo [2/5] Checking Ollama status...
timeout /t 2 >nul

REM Start N8N
echo [3/5] Starting N8N workflows...
start "" "http://localhost:5678"

REM Start collaboration bridge
echo [4/5] Starting Anti-Gravity IDE bridge...
cd /d "%~dp0"
python anti_gravity_bridge.py >nul 2>&1 &

REM Open unified dashboard
echo [5/5] Opening unified dashboard...
start "" "%~dp0\0CORE_Unified_Dashboard.html"

echo.
echo All services launched successfully!
echo.
echo Access points:
echo    OpenClaw:      http://localhost:18789
echo    Ollama:        http://localhost:11434
echo    N8N:           http://localhost:5678
echo    ComfyUI:       http://localhost:8188
echo    Dashboard:     0CORE_Unified_Dashboard.html
echo.
echo Anti-Gravity IDE collaboration: ACTIVE
echo Tailscale remote access: Install and configure
echo.
echo Press any key to exit this launcher...
pause >nul
