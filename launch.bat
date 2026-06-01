@echo off
echo.
echo ==========================================
echo    AI Career Recommendation System
echo ==========================================
echo.

cd /d C:\Users\HomePC\Documents\career-recommender

echo Activating environment...
set PYTHONPATH=%cd%

echo Launching app...
streamlit run app/main.py

pause