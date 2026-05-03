# Quick Reference - Commands Cheat Sheet

## Installation Commands

### Backend Setup
```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Frontend Setup
```bash
# Navigate to frontend
cd frontend

# Install Node packages
npm install
```

## Running the Application

### Option 1: Individual Terminals (Recommended for Development)

**Terminal 1 - Backend:**
```bash
cd backend
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm start
```

### Option 2: Quick Start Scripts

**Windows:**
```bash
start.bat
```

**macOS/Linux:**
```bash
chmod +x start.sh
./start.sh
```

## Accessing the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Common Development Tasks

### Backend Commands

```bash
# Start backend with auto-reload
python main.py
# or
uvicorn main:app --reload

# Run on different port
uvicorn main:app --reload --port 8001

# View API docs
# Open browser to http://localhost:8000/docs
```

### Frontend Commands

```bash
# Start frontend development server
npm start

# Build for production
npm run build

# Run tests
npm test

# Eject configuration (caution!)
npm eject
```

## Database Commands (if using MongoDB)

```bash
# Start MongoDB service (Windows)
mongod

# Start MongoDB service (macOS with Homebrew)
brew services start mongodb-community

# Connect to MongoDB
mongo

# Show databases
show dbs

# Use specific database
use farmer_crop_analyzer
```

## Troubleshooting Commands

```bash
# Check Python version
python --version

# Check Node.js version
node --version

# Check npm version
npm --version

# Kill process on port 8000 (Backend)
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -i :8000
kill -9 <PID>

# Kill process on port 3000 (Frontend)
# Windows:
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -i :3000
kill -9 <PID>

# Clear npm cache
npm cache clean --force

# Reinstall node_modules
rm -rf node_modules package-lock.json
npm install

# Deactivate Python virtual environment
deactivate

# View Python installed packages
pip list

# Upgrade pip
pip install --upgrade pip
```

## Testing API Endpoints

### Using cURL

```bash
# Health check
curl http://localhost:8000/api/health

# Get model info
curl http://localhost:8000/api/model-info

# Analyze image
curl -X POST \
  -H "Content-Type: multipart/form-data" \
  -F "file=@test_image.jpg" \
  -F "language=en" \
  http://localhost:8000/api/analyze

# Create farmer
curl -X POST \
  -H "Content-Type: application/json" \
  -d '{"name":"Test Farmer","village":"Test","district":"Test","state":"Test"}' \
  http://localhost:8000/api/farmers

# List farmers
curl http://localhost:8000/api/farmers
```

### Using Python

```python
import requests

# Analyze image
with open('test.jpg', 'rb') as f:
    response = requests.post(
        'http://localhost:8000/api/analyze',
        files={'file': f}
    )
    print(response.json())

# Create farmer
data = {
    "name": "Test Farmer",
    "village": "Test",
    "district": "Test",
    "state": "Test"
}
response = requests.post('http://localhost:8000/api/farmers', json=data)
print(response.json())
```

## File Locations

```
FarmerCropAnalyzerApp/
├── README.md                    # Project overview
├── SETUP_GUIDE.md               # Detailed setup instructions
├── start.bat                    # Quick start for Windows
├── start.sh                     # Quick start for Unix
├── QUICK_REFERENCE.md           # This file
│
├── frontend/                    # React application
│   ├── package.json            # Node dependencies
│   ├── public/
│   ├── src/
│   │   ├── App.js              # Main component
│   │   ├── components/         # Reusable components
│   │   └── hooks/              # Custom hooks
│   └── node_modules/           # Installed packages
│
├── backend/                     # FastAPI application
│   ├── requirements.txt        # Python dependencies
│   ├── main.py                 # FastAPI app
│   ├── config.py               # Configuration
│   ├── routes/                 # API endpoints
│   ├── models/                 # Data models
│   ├── ml_model/               # Disease detection
│   ├── utils/                  # Helper functions
│   ├── venv/                   # Virtual environment
│   ├── uploads/                # Uploaded images
│   └── .env.example            # Environment template
│
└── docs/                        # Documentation
    ├── CODE_OVERVIEW.md        # Code structure
    ├── API_TESTING.md          # Testing guide
    └── VS_CODE_SETUP.md        # VS Code config
```

## Environment Variables

**Backend (.env file)**
```env
DEBUG=True
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=farmer_crop_analyzer
UPLOAD_DIR=./uploads
HOST=0.0.0.0
PORT=8000
```

## Port Information

| Service | Port | URL |
|---------|------|-----|
| Frontend | 3000 | http://localhost:3000 |
| Backend API | 8000 | http://localhost:8000 |
| MongoDB | 27017 | mongodb://localhost:27017 |

## Performance Tips

1. **Frontend**:
   - Images < 5MB recommended
   - Clear browser cache if issues occur
   - Use Chrome/Firefox for best performance

2. **Backend**:
   - Use SSD for faster file operations
   - Increase RAM for better performance
   - Monitor disk space for uploads

3. **Database**:
   - Index frequently queried fields
   - Archive old records
   - Regular backups

## Useful Links

- Python Documentation: https://docs.python.org/
- FastAPI: https://fastapi.tiangolo.com/
- React: https://react.dev/
- Node.js: https://nodejs.org/
- MongoDB: https://docs.mongodb.com/
- TensorFlow: https://www.tensorflow.org/
