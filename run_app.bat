@echo off
REM Parkinson's Disease Prediction System - Windows Launcher
REM This script sets up and runs the application on Windows

echo ================================================
echo Parkinson's Disease Prediction System
echo ================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo [1/4] Checking Python installation...
python --version
echo.

REM Check if requirements are installed
echo [2/4] Checking dependencies...
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo Installing required packages...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
) else (
    echo Dependencies already installed
)
echo.

REM Check if model files exist
echo [3/4] Checking model files...
if not exist parkinsons_model.pkl (
    echo Model not found. Training model...
    python train_model.py
    if errorlevel 1 (
        echo ERROR: Model training failed
        pause
        exit /b 1
    )
) else (
    echo Model files found
)
echo.

REM Check if database exists
if not exist parkinsons_predictions.db (
    echo Database not found. Do you want to create sample data? (Y/N)
    set /p create_sample=
    if /i "%create_sample%"=="Y" (
        python init_database.py
    )
)
echo.

REM Start the application
echo [4/4] Starting application...
echo.
echo ================================================
echo Application will open in your default browser
echo Press Ctrl+C to stop the server
echo ================================================
echo.

streamlit run app.py

pause
