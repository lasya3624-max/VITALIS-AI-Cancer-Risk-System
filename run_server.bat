@echo off
TITLE VITALIS Server
CLS

ECHO ==========================================
ECHO      VITALIS SYSTEM STARTUP
ECHO ==========================================

:: Check for Python
python --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    ECHO [ERROR] Python is not installed or not in PATH.
    PAUSE
    EXIT /B
)

:: Install Dependencies
ECHO [INFO] Checking dependencies...
pip install -r requirements.txt
IF %ERRORLEVEL% NEQ 0 (
    ECHO [WARNING] Could not install some dependencies. Attempting to start anyway...
)

:START_SERVER
ECHO.
ECHO [INFO] Starting VITALIS Server...
ECHO [INFO] Press Ctrl+C to stop.
ECHO.

python app.py

ECHO.
ECHO [WARNING] Server Crashed or Stopped!
ECHO [INFO] Restarting in 3 seconds...
timeout /t 3
GOTO START_SERVER
