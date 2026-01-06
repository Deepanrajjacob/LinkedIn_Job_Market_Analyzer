@echo off
echo ========================================
echo LinkedIn Job Market Trends Analyzer
echo ========================================
echo.

echo Starting the LinkedIn Job Market Analysis Platform...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

echo Python found. Checking dependencies...

REM Check if requirements are installed
python -c "import flask, pandas, numpy, plotly" >nul 2>&1
if errorlevel 1 (
    echo Installing required dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
)

echo Dependencies OK. Starting web application...
echo.
echo The application will start at: http://localhost:5000
echo Press Ctrl+C to stop the application
echo.

REM Start the Flask application
python app.py

pause
