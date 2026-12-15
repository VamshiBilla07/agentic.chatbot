@echo off
cd /d "%~dp0"
echo Starting CoffeeChatAgent (ADK Web UI) on http://127.0.0.1:8000 ...
"%~dp0.venv\Scripts\python.exe" -m google.adk.cli web
pause
