# Farmer Crop Analyzer - Complete Setup Guide

## 📋 Overview

This is a full-stack application that helps farmers identify crop diseases through image analysis. It features:

- **Frontend**: React web application with image upload and results display
- **Backend**: FastAPI Python API with machine learning disease detection
- **Languages**: English, Hindi, Kannada support
- **Features**: Voice output, offline caching, farmer profiles, diagnosis history

## 🏗️ Architecture

```
FarmerCropAnalyzerApp/
├── frontend/                 # React web application
│   ├── public/              # Static files
│   ├── src/                 # React source code
│   │   ├── components/      # Reusable components
│   │   ├── hooks/           # Custom React hooks
│   │   ├── App.js           # Main app component
│   │   └── index.js         # Entry point
│   └── package.json         # Node dependencies
│
├── backend/                 # FastAPI Python application
│   ├── routes/              # API endpoints
│   │   ├── analyze.py       # Image analysis
│   │   ├── farmers.py       # Farmer management
│   │   └── history.py       # Diagnosis history
│   ├── models/              # Database models
│   ├── ml_model/            # ML disease detection
│   ├── utils/               # Helper functions
│   ├── config.py            # Configuration
│   ├── main.py              # FastAPI app
│   └── requirements.txt     # Python dependencies
│
└── docs/                    # Documentation
```

## 🚀 Quick Start (5 minutes)

### Prerequisites
- **Node.js** (v14+) - [Download](https://nodejs.org/)
- **Python** (3.8+) - [Download](https://www.python.org/)
- **Git** (optional) - [Download](https://git-scm.com/)

### Step 1: Install Backend Dependencies

```bash
# Navigate to backend folder
cd backend

# Create a virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install Python packages
pip install -r requirements.txt
```

### Step 2: Start Backend Server

```bash
# From backend directory (with venv activated)
python main.py

# OR use uvicorn directly
uvicorn main:app --reload --port 8000
```

✅ Backend running on: `http://localhost:8000`

### Step 3: Install Frontend Dependencies

Open a **new terminal** and:

```bash
# Navigate to frontend folder
cd frontend

# Install Node packages
npm install
```

### Step 4: Start Frontend Server

```bash
# From frontend directory
npm start
```

✅ Frontend running on: `http://localhost:3000`

---

## 📱 Using the Application

1. **Open Browser**: Go to `http://localhost:3000`
2. **Upload Image**: Click to upload or drag a crop image
3. **View Results**: See disease diagnosis with confidence score
4. **Listen**: Click "Listen" button for voice output
5. **Download**: Save diagnosis report as text file
6. **Language**: Switch between English, Hindi, Kannada

---

## 🔧 Backend API Endpoints

### Analyze Image
```
POST /api/analyze
- file: Image file (JPG, PNG, WebP)
- language: en, hi, kn (optional)
- farmer_id: Farmer ID (optional)

Response:
{
  "disease_name": "Early Blight",
  "confidence": 0.92,
  "severity": "high",
  "description": "...",
  "symptoms": [...],
  "treatment": "...",
  "prevention": "..."
}
```

### Farmer Management
```
POST /api/farmers              - Create farmer profile
GET /api/farmers/{id}          - Get farmer profile
PUT /api/farmers/{id}          - Update farmer profile
GET /api/farmers               - List all farmers
```

### Diagnosis History
```
GET /api/diagnoses/{id}                    - Get diagnosis
GET /api/farmers/{farmer_id}/diagnoses     - Get farmer's diagnoses
GET /api/diagnoses                         - List all diagnoses
GET /api/statistics                        - Get statistics
```

### Info Endpoints
```
GET /api/health                - Health check
GET /api/model-info            - Model information
GET /                           - API info
```

---

## 🗣️ Multi-Language Support

The app supports three languages:

| Language | Code | Regions |
|----------|------|---------|
| English | `en` | Global |
| Hindi | `hi` | India-wide |
| Kannada | `kn` | Karnataka |

Language can be:
- Selected in frontend UI
- Passed as query parameter: `/api/analyze?language=hi`

---

## 🎤 Voice Output Features

- **Text-to-Speech**: Click "Listen" button in results
- **Accessible**: Helps farmers with low literacy
- **Multi-language**: Works in English, Hindi, Kannada
- **Browser Support**: Works in Chrome, Firefox, Edge, Safari

---

## 💾 Offline Caching

- Images analyzed are cached locally in browser
- Previous results available without internet
- Data stored in browser's localStorage
- Cache cleared when browser storage is cleared

---

## 🤖 Disease Detection

The model detects:
1. **Early Blight** - Brown spots on leaves
2. **Late Blight** - Water-soaked lesions
3. **Powdery Mildew** - White powder coating
4. **Leaf Spot** - Various fungal diseases
5. **Pest Damage** - Insect damage
6. **Nutrient Deficiency** - Nutritional issues
7. **Healthy** - No disease detected

Each result includes:
- Disease name and confidence score
- Severity level (low, medium, high, critical)
- Detailed description
- List of symptoms
- Treatment recommendations
- Prevention methods

---

## 📊 Database (MongoDB)

To use MongoDB (optional):

1. **Install MongoDB**: [Download](https://www.mongodb.com/try/download/community)

2. **Start MongoDB**:
```bash
# Windows
mongod

# macOS (if installed via Homebrew)
brew services start mongodb-community

# Linux
sudo systemctl start mongod
```

3. **Update Backend Config**:
   - Edit `backend/config.py`
   - Change `MONGODB_URL` to your MongoDB connection string
   - Uncomment MongoDB integration in routes

Currently, the app uses **in-memory storage** for demo purposes.

---

## 🧪 Testing the API

### Using cURL

```bash
# Upload and analyze an image
curl -X POST \
  -H "Content-Type: multipart/form-data" \
  -F "file=@path/to/image.jpg" \
  -F "language=en" \
  http://localhost:8000/api/analyze

# Get model info
curl http://localhost:8000/api/model-info

# Health check
curl http://localhost:8000/api/health
```

### Using Python

```python
import requests

# Analyze image
with open('tomato_leaf.jpg', 'rb') as f:
    files = {'file': f}
    params = {'language': 'en'}
    response = requests.post(
        'http://localhost:8000/api/analyze',
        files=files,
        params=params
    )
    print(response.json())
```

### Using Swagger UI

1. Go to: `http://localhost:8000/docs`
2. Try endpoints directly in the browser

---

## 🔌 Troubleshooting

### Port Already in Use
```bash
# Backend running on 8000 but port is taken?
uvicorn main:app --reload --port 8001

# Frontend running on 3000 but port is taken?
PORT=3001 npm start
```

### CORS Errors
- Ensure backend is running on `http://localhost:8000`
- Check `CORS_ORIGINS` in `backend/config.py`
- Add your frontend URL if different

### Virtual Environment Issues
```bash
# Recreate virtual environment
rmdir venv
python -m venv venv
venv\Scripts\activate  # Windows or source venv/bin/activate on macOS/Linux
pip install -r requirements.txt
```

### Module Not Found Errors
```bash
# Make sure you're in correct directory:
# For backend: cd backend && venv\Scripts\activate && python main.py
# For frontend: cd frontend && npm start
```

### Image Upload Not Working
- Ensure image is JPG, PNG, or WebP
- File size must be less than 10MB
- Check browser console for errors (F12)

---

## 📁 File Structure Explanation

### Frontend Components

**ImageUpload.js**: Handles image file selection and preview
- Accepts files via click or drag-drop
- Validates file type and size
- Shows loading spinner during analysis

**ResultsDisplay.js**: Shows analysis results
- Disease name and confidence
- Severity indicator
- Symptoms, treatment, prevention
- Download report button

**VoiceOutput.js**: Text-to-speech functionality
- Reads analysis results aloud
- Multi-language support
- Browser's native Web Speech API

**LanguageSwitcher.js**: Language selection
- Three language options
- Updates entire app instantly

### Backend Components

**main.py**: FastAPI application
- Router configuration
- CORS middleware
- Startup/shutdown handlers

**disease_detector.py**: ML disease detection
- Image preprocessing
- Disease classification
- Heuristic-based detection
- Severity scoring

**farmers.py**: Farmer profile management
- Create/read/update/delete operations
- Profile storage

**analyze.py**: Image analysis endpoint
- File validation
- Disease detection
- Result formatting

**history.py**: Diagnosis record management
- Save analysis results
- Query history
- Statistics

---

## 🚀 Deployment Guide

### Docker Deployment
See `docs/DOCKER_DEPLOYMENT.md` for containerization

### Cloud Deployment
See `docs/CLOUD_DEPLOYMENT.md` for AWS/GCP/Azure

### Production Checklist
- [ ] Replace in-memory storage with MongoDB
- [ ] Train ML model with real disease dataset
- [ ] Add authentication (JWT tokens)
- [ ] Set up SSL/TLS certificates
- [ ] Configure environment variables
- [ ] Set up logging and monitoring
- [ ] Implement rate limiting
- [ ] Add unit and integration tests

---

## 📚 Additional Resources

### Machine Learning Models
- PlantVillage Dataset: https://plantvillage.psu.edu/
- Kaggle Plant Disease: https://www.kaggle.com/saroz014/plant-disease-detection-dataset
- TensorFlow Transfer Learning: https://www.tensorflow.org/tutorials/images/transfer_learning

### Frontend Libraries Used
- React: https://react.dev/
- Axios: https://axios-http.com/

### Backend Frameworks
- FastAPI: https://fastapi.tiangolo.com/
- MongoDB: https://www.mongodb.com/
- TensorFlow: https://www.tensorflow.org/

---

## 📞 Support

For issues and questions:
1. Check troubleshooting section above
2. Review API documentation at `http://localhost:8000/docs`
3. Check console logs for error messages

---

## 📄 License

This project is provided as-is for educational and farming support purposes.

---

## 🤝 Contributing

To improve this application:
1. Improve disease detection accuracy
2. Add more language support
3. Optimize for offline usage
4. Add mobile app (React Native)
5. Improve UI/UX

---

**Happy Farming! 🌾**
