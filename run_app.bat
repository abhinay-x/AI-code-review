@echo off
echo ===========================================
echo   Automated Code Review System - Launcher
echo ===========================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH.
    pause
    exit /b
)

:: Install dependencies if flag passed
if "%1"=="--install" (
    echo [INFO] Installing dependencies...
    pip install -r requirements.txt
)

:: Run the application
echo [INFO] Starting Streamlit App...
streamlit run app/main.py

pause
