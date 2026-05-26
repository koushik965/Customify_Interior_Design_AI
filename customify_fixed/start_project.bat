@echo off
echo ============================================
echo   Starting Customify - AI Interior Designer
echo ============================================
echo.

echo Starting Backend API on http://localhost:8000 ...
start "Customify Backend" cmd /k "cd backend && venv\Scripts\activate && python main.py"

echo Waiting 3 seconds for backend to start...
timeout /t 3 /nobreak > nul

echo Starting Frontend on http://localhost:3000 ...
start "Customify Frontend" cmd /k "cd frontend && npm start"

echo.
echo ============================================
echo   Both servers starting!
echo   Backend:  http://localhost:8000
echo   Frontend: http://localhost:3000
echo   API Docs: http://localhost:8000/docs
echo ============================================
