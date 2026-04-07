@echo off
REM =====================================================
REM Fraudulent Credit Card Detection - Easy Setup Script
REM =====================================================

echo.
echo ╔═════════════════════════════════════════════════════════╗
echo ║  FRAUD DETECTION - AUTOMATED SETUP                      ║
echo ╚═════════════════════════════════════════════════════════╝
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo [INFO] Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [OK] Python found
echo.

REM Create virtual environment
if not exist venv (
    echo [STEP 1] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] Failed to create virtual environment
        pause
        exit /b 1
    )
    echo [OK] Virtual environment created
) else (
    echo [OK] Virtual environment already exists
)

echo.
echo [STEP 2] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)
echo [OK] Virtual environment activated

echo.
echo [STEP 3] Installing dependencies...
pip install --upgrade pip --quiet
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)
echo [OK] All dependencies installed

echo.
echo [STEP 4] Training machine learning models...
echo [INFO] This may take 5-15 minutes...
echo.
python ml_model\train_model.py
if errorlevel 1 (
    echo [ERROR] Model training failed
    echo [INFO] Check:
    echo   1. Dataset files in 'datasets' folder
    echo   2. Dataset has 'is_fraud' or 'Class' column
    echo   3. Dataset has numeric features V1-V28 and Amount
    pause
    exit /b 1
)
echo.
echo [OK] Models trained successfully!

echo.
echo ╔═════════════════════════════════════════════════════════╗
echo ║  SETUP COMPLETE!                                        ║
echo ║                                                         ║
echo ║  To start the Django server, run:                      ║
echo ║  python manage.py runserver                            ║
echo ║                                                         ║
echo ║  Then open: http://localhost:8000                      ║
echo ╚═════════════════════════════════════════════════════════╝
echo.

pause
