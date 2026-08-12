@echo off
REM ===================================================================
REM  IFZA Care - Hospital Management System
REM  Double-click this file to start the website.
REM  Close this black window when you are finished.
REM ===================================================================

title IFZA Care - Hospital Management System
cd /d "%~dp0"

echo.
echo   ==============================================
echo      IFZA CARE - Hospital Management System
echo   ==============================================
echo.

REM --- First run? Build the toolbox and the database automatically ---
if not exist ".venv\Scripts\python.exe" (
    echo   First-time setup. This happens once and takes a minute...
    echo.
    python -m venv .venv
    if errorlevel 1 (
        echo.
        echo   ERROR: Python was not found on this computer.
        echo   Install it from https://www.python.org/downloads/
        echo   and tick "Add Python to PATH" during setup.
        echo.
        pause
        exit /b 1
    )
    echo   Installing Django...
    ".venv\Scripts\python.exe" -m pip install --quiet --upgrade pip
    ".venv\Scripts\python.exe" -m pip install --quiet -r requirements.txt
    echo   Building the database...
    ".venv\Scripts\python.exe" manage.py migrate
    ".venv\Scripts\python.exe" manage.py seed_demo
    echo.
    echo   Setup finished.
    echo.
)

REM --- Make sure the database is up to date (instant if nothing changed) ---
".venv\Scripts\python.exe" manage.py migrate --no-input >nul 2>&1

echo   Starting the website...
echo.
echo   Address:   http://127.0.0.1:8000/
echo   Username:  admin
echo   Password:  admin12345
echo.
echo   Your browser will open in a few seconds.
echo   To STOP the website, just close this window.
echo.
echo   --------------------------------------------------------

REM --- Open the browser a few seconds later, once the server is awake ---
start "" /min cmd /c "timeout /t 4 /nobreak >nul & start "" http://127.0.0.1:8000/"

REM --- Run the server (this window stays open while it runs) ---
".venv\Scripts\python.exe" manage.py runserver 127.0.0.1:8000

REM --- If we get here the server stopped or failed; keep the window open ---
echo.
echo   The website has stopped.
echo.
pause
