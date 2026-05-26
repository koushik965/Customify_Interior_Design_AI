#!/usr/bin/env bash
# Customify — start both servers (Linux/macOS)
set -e

echo "🚀 Starting Customify..."

# Start backend in background
cd backend
if [ -d venv ]; then
  source venv/bin/activate
fi
uvicorn main:app --reload --port 8000 &
BACKEND_PID=$!
cd ..

# Give backend a moment to start
sleep 2

# Start frontend
cd frontend
npm start &
FRONTEND_PID=$!
cd ..

echo ""
echo "✅ Customify is running!"
echo "   Backend:  http://localhost:8000  (API docs: http://localhost:8000/docs)"
echo "   Frontend: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop both servers."

# Wait and clean up on exit
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; echo 'Stopped.'" SIGINT SIGTERM
wait
