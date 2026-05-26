#!/usr/bin/env bash
# Customify — local dev setup (Linux/macOS)
set -e

echo "🏠 Customify Setup"
echo "=================="

# Backend
echo ""
echo "📦 Installing Python dependencies..."
cd backend
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip -q
pip install -r requirements.txt -q
mkdir -p uploads outputs
deactivate
cd ..

# Frontend
echo ""
echo "📦 Installing Node dependencies..."
cd frontend
npm install --legacy-peer-deps
cd ..

echo ""
echo "✅ Setup complete!"
echo ""
echo "To start the project:"
echo "  1. Backend:  cd backend && source venv/bin/activate && uvicorn main:app --reload --port 8000"
echo "  2. Frontend: cd frontend && npm start"
echo ""
echo "  Or simply run: bash start_project.sh"
