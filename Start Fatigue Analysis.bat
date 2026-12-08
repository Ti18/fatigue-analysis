@echo off
setlocal
cd /d "%~dp0"

echo ================================================
echo           FATIGUE ANALYSIS - LOCAL
echo ================================================
echo.
where py >nul 2>nul
if errorlevel 1 (
    echo Python was not found. Install Python 3.10 or newer and try again.
    echo https://www.python.org/downloads/
    pause
    exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
    echo First launch: creating the Python environment...
    py -m venv .venv
    if errorlevel 1 goto failed
)

if not exist ".venv\Scripts\streamlit.exe" (
    echo Installing the application dependencies...
    ".venv\Scripts\python.exe" -m pip install --disable-pip-version-check -r requirements.txt
    if errorlevel 1 goto failed
)

echo.
echo Starting Fatigue Analysis.
echo Browser history is saved only after you enable it in the app. No account is needed.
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
