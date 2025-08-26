@echo off
echo ====================================
echo    Metadata Extractor Tool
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

echo Python found. Starting metadata extraction...
echo.

REM Change to script directory
cd /d "%~dp0"

REM Run the metadata extractor
python metadata_extractor.py %*

echo.
echo Process completed. Check the 'output' folder for results.
echo.
pause
