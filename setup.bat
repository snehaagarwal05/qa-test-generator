@echo off
echo ====================================
echo QA Test Case Generator Setup
echo ====================================
echo.

echo Step 1: Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    echo Please ensure Python is installed and in PATH
    pause
    exit /b 1
)
echo Virtual environment created successfully!
echo.

echo Step 2: Activating virtual environment...
call venv\Scripts\activate
echo.

echo Step 3: Installing dependencies...
echo This may take 10-15 minutes on first run...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.

echo Step 4: Creating test_cases directory...
if not exist "test_cases" mkdir test_cases
echo.

echo ====================================
echo Setup Complete!
echo ====================================
echo.
echo To run the application:
echo 1. Run: venv\Scripts\activate
echo 2. Run: python app.py
echo 3. Open browser: http://localhost:5000
echo.
pause