#!/bin/bash
# Quick start script for Farmer Crop Analyzer on macOS/Linux

echo ""
echo "================================================"
echo "  Farmer Crop Analyzer - Quick Start (Unix)"
echo "================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python is not installed"
    echo "Install Python from: https://www.python.org/"
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "Error: Node.js is not installed"
    echo "Install Node.js from: https://nodejs.org/"
    exit 1
fi

echo "Python version:"
python3 --version
echo ""
echo "Node.js version:"
node --version
echo ""

# Start Backend
echo "Starting Backend Server..."
cd "$(dirname "$0")/backend"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install requirements if needed
if ! python3 -c "import fastapi" 2>/dev/null; then
    echo "Installing Python dependencies..."
    pip install -r requirements.txt
fi

# Start backend in background
python main.py &
BACKEND_PID=$!

echo "Backend starting on http://localhost:8000"
echo ""

# Start Frontend
echo "Starting Frontend Server..."
cd "../frontend"

# Install Node packages if needed
if [ ! -d "node_modules" ]; then
    echo "Installing Node dependencies..."
    npm install
fi

# Start frontend
npm start &
FRONTEND_PID=$!

echo "Frontend starting on http://localhost:3000"
echo ""

echo "================================================"
echo "  Servers are starting..."
echo "  - Backend: http://localhost:8000"
echo "  - Frontend: http://localhost:3000"
echo "  - API Docs: http://localhost:8000/docs"
echo "================================================"
echo ""
echo "Opening browser..."
sleep 5
open http://localhost:3000 2>/dev/null || xdg-open http://localhost:3000 2>/dev/null

echo ""
echo "Press Ctrl+C to stop all servers"
echo ""

# Wait for all background processes
wait
