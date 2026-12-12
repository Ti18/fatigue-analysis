@echo off
setlocal
cd /d "%~dp0"

echo ================================================
echo           FATIGUE ANALYSIS 0.4.0
echo ================================================
echo.
where py >nul 2>nul
if errorlevel 1 (
    echo Python Launcher was not found. Install Python 3.14 from python.org and try again.
    echo https://www.python.org/downloads/windows/
    pause
    exit /b 1
)

py -3.14 --version >nul 2>nul
if errorlevel 1 (
    echo Python 3.14 was not found. Install CPython 3.14 and enable the Python Launcher.
    echo https://www.python.org/downloads/windows/
    pause
    exit /b 1
)

if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -c "import sys; raise SystemExit(0 if sys.version_info[:2] == (3, 14) else 1)"
    if errorlevel 1 (
        echo The existing .venv folder does not use Python 3.14.
        echo Rename or remove .venv, then run this launcher again.
        pause
        exit /b 1
    )
) else (
    echo First launch: creating the Python 3.14 environment...
    py -3.14 -m venv .venv
    if errorlevel 1 goto failed
)

if not exist ".venv\Scripts\streamlit.exe" (
    echo Installing application dependencies...
    ".venv\Scripts\python.exe" -m pip install --upgrade pip
    if errorlevel 1 goto failed
    ".venv\Scripts\python.exe" -m pip install -r requirements.txt
    if errorlevel 1 goto failed
)

echo.
echo Starting Fatigue Analysis 0.4.0.
echo Current answers are processed by Streamlit; browser history is optional and requires consent.
echo.
".venv\Scripts\python.exe" -m streamlit run app.py
if errorlevel 1 goto failed
endlocal
exit /b 0

:failed
echo.
echo The app could not start. Check the message above and try again.
pause
endlocal
exit /b 1
