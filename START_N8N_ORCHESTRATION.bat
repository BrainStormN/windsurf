@echo off
title 0CORE N8N Multi-Processing Orchestration
echo.
echo ==========================================
echo     0CORE - N8N ORCHESTRATION SYSTEM
echo     ComfyUI + Multi-Transcoding + Agents
echo ==========================================
echo.
echo 🚀 Installing N8N and dependencies...
echo 🎬 Setting up YouTube processing pipeline...
echo 🤖 Configuring multi-agent system...
echo 🎨 Connecting ComfyUI workflows...
echo.
echo 📦 Components being installed:
echo   - N8N workflow automation
echo   - Wispr, Whisper, Azure Speech transcoders
echo   - ComfyUI video processing
echo   - NPL, Math, Wolfram, DeepMind agents
echo   - YouTube download and scrubbing
echo   - PowerShell automation (no clicking!)
echo.
echo 🌐 N8N will open at: http://localhost:5678
echo 🎨 ComfyUI will open at: http://localhost:8188
echo.
echo 🚀 Starting full orchestration system...
python N8N_ORCHESTRATION_WORKFLOW.py
echo.
echo ✅ N8N orchestration system ready!
echo.
echo 🎯 Next steps:
echo 1. Open N8N at http://localhost:5678
echo 2. Import the workflow from n8n_workflows/
echo 3. Start processing YouTube videos
echo 4. Monitor agent activity and progress
echo.
echo 🤖 PowerShell automation ready:
echo   Run: .\0CORE_Automation.ps1 -StartAll
echo.
pause
