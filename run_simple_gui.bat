@echo off
echo ====================================
echo  Simple Metadata Extractor GUI
echo ====================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.6+ and try again
    pause
    exit /b 1
)

echo Starting Simple GUI application...

REM Change to script directory
cd /d "%~dp0"

REM Run the simple GUI version
python simple_gui.py

pause
