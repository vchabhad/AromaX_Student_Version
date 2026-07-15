@echo off
cd /d "%~dp0"
TITLE AromaX Executive Dashboard Server
COLOR 0A

echo ====================================================
echo   Starting AromaX Executive Dashboard...
echo ====================================================
echo.
echo The dashboard is starting up. It will open in your 
echo default web browser automatically in just a moment...
echo.
echo IMPORTANT: DO NOT CLOSE THIS WINDOW!
echo If you close this command window, the dashboard server 
echo will automatically shut down.
echo.

:: Run the Streamlit app
python -m streamlit run app.py

:: If it fails, pause so the user can see the error
pause
