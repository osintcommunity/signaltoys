@echo off
REM Signal Toys for Windows: first run installs, later runs just start
cd /d "%~dp0"
where python >nul 2>nul || (echo Python was not found. Install it from https://www.python.org/downloads/ & pause & exit /b 1)
if not exist .venv (
  echo Creating the virtual environment...
  python -m venv .venv || (echo Could not create .venv & pause & exit /b 1)
  .venv\Scripts\python -m pip install -q --upgrade pip
  .venv\Scripts\python -m pip install -q -r requirements.txt
)
if not exist data echo Note: no data folder - camera layers use live OSM data.
echo Starting Signal Toys: http://localhost:8080
start "" cmd /c "timeout /t 8 >nul & start http://localhost:8080"
.venv\Scripts\python app_v2.py
pause
