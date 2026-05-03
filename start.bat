@echo off
REM Quick start script for Farmer Crop Analyzer on Windows
REM This script starts both frontend and backend servers

echo.
echo ================================================
echo   Farmer Crop Analyzer - Quick Start (Windows)
echo ================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Download Python from: https://www.python.org/
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo Error: Node.js is not installed or not in PATH
    echo Download Node.js from: https://nodejs.org/
    pause
    exit /b 1
)

echo Python version:
python --version
echo.
echo Node.js version:
node --version
echo.

REM Start Backend
echo Starting Backend Server...
cd /d "%~dp0backend"

REM Create virtual environment if it doesn't exist
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install requirements if needed
if not exist venv\Lib\site-packages\fastapi (
    echo Installing Python dependencies...
    pip install -r requirements.txt
)

REM Start backend in a new window
start "Backend Server" cmd /k "python main.py"

echo Backend starting on http://localhost:8000
echo.

REM Start Frontend
echo Starting Frontend Server...
cd /d "%~dp0frontend"

REM Install Node packages if needed
if not exist node_modules (
    echo Installing Node dependencies...
    call npm install
)

REM Start frontend
start "Frontend Server" cmd /k "npm start"

echo Frontend starting on http://localhost:3000
echo.

echo ================================================
echo   Servers are starting...
echo   - Backend: http://localhost:8000
echo   - Frontend: http://localhost:3000
echo   - API Docs: http://localhost:8000/docs
echo ================================================
echo.
echo Opening browser...
timeout /t 5 /nobreak
start http://localhost:3000

echo.
echo Press any key to continue...
pause
