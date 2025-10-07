@echo off
echo Setting up environment variables for LLM-Powered Gmail Management...
echo.

set GEMINI_API_KEY=AIzaSyADwty8bQ4HvVImfsKcAC_RtyoxKRX1Ol8

echo Environment variables set:
echo GEMINI_API_KEY=%GEMINI_API_KEY%
echo.

echo Now running the application...
python run.py

pause
