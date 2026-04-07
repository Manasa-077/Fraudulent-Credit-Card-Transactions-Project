@echo off
REM =====================================================
REM Django Development Server Starter
REM =====================================================

echo.
echo ╔═════════════════════════════════════════════════════╗
echo ║  Starting Django Development Server...              ║
echo ╚═════════════════════════════════════════════════════╝
echo.

REM Activate virtual environment
if exist venv (
    call venv\Scripts\activate.bat
) else (
    echo [WARNING] Virtual environment not found
    echo [INFO] Run setup.bat first
)

REM Start Django server
python manage.py runserver

echo.
pause
