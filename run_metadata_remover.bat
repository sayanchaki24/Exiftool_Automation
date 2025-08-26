@echo off
echo ====================================
echo    Metadata Remover Tool
echo ====================================
echo.
echo WARNING: This tool will remove metadata from your files!
echo Original files will be preserved in the input directory.
echo Cleaned files will be saved in the output directory.
echo.

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.6+ and try again
    pause
    exit /b 1
)

echo Python found. Starting metadata removal...
echo.

REM Change to script directory
cd /d "%~dp0"

REM Run the metadata remover
python metadata_remover.py %*

echo.
echo Process completed. Check the 'cleaned_files' and 'removal_reports' folders for results.
echo.
pause
