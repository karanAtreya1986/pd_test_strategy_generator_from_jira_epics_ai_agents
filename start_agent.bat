@echo off
echo Starting EpicStrat AI Local Server...
echo -------------------------------------
echo 1. Installing dependencies...
python -m pip install requests python-dotenv fastapi uvicorn pypdf
echo 2. Launching Backend and Frontend...
echo Server will be available at http://localhost:8000
echo -------------------------------------
python main.py
pause
