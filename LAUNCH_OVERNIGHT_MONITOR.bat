@echo off
if "%1"=="hidden" goto :run
start /min "" "%~f0" hidden
goto :eof
:run
pythonw "%~dp0\0CORE_Overnight_Monitor.py"
