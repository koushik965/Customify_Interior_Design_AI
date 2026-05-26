@echo off
echo ============================================
echo   Customify - AI Interior Designer Setup
echo ============================================
echo.

echo [1/4] Setting up Python virtual environment...
cd backend
python -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
echo Backend dependencies installed!
cd ..

echo.
echo [2/4] Installing frontend dependencies...
cd frontend
npm install
cd ..

echo.
echo ============================================
echo   Setup Complete!
echo   
echo   To START the project:
echo     Run: start_project.bat
echo ============================================
pause
