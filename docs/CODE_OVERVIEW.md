# Project Structure and Code Overview

## Quick Navigation

### Frontend (React)
- **Main App**: [frontend/src/App.js](../frontend/src/App.js)
  - State management for image upload and analysis
  - Handles API calls to backend
  - Implements offline caching

- **Components**:
  - [ImageUpload.js](../frontend/src/components/ImageUpload.js) - File upload with preview
  - [ResultsDisplay.js](../frontend/src/components/ResultsDisplay.js) - Shows analysis results
  - [VoiceOutput.js](../frontend/src/components/VoiceOutput.js) - Text-to-speech
  - [LanguageSwitcher.js](../frontend/src/components/LanguageSwitcher.js) - Language selection

- **Hooks**:
  - [useTranslations.js](../frontend/src/hooks/useTranslations.js) - Multi-language support

### Backend (FastAPI)
- **Main API**: [backend/main.py](../backend/main.py)
  - FastAPI application setup
  - CORS configuration
  - Routes registration

- **Routes**:
  - [analyze.py](../backend/routes/analyze.py) - Image analysis endpoint
  - [farmers.py](../backend/routes/farmers.py) - Farmer profile management
  - [history.py](../backend/routes/history.py) - Diagnosis history

- **ML Components**:
  - [disease_detector.py](../backend/ml_model/disease_detector.py) - Disease detection logic
  - [model_utils.py](../backend/ml_model/model_utils.py) - ML utilities

- **Models**:
  - [farmer.py](../backend/models/farmer.py) - Farmer profile schema
  - [diagnosis.py](../backend/models/diagnosis.py) - Diagnosis record schema

- **Configuration**:
  - [config.py](../backend/config.py) - App configuration
  - [.env.example](../backend/.env.example) - Environment variables template

## Code Comments

All code includes detailed comments explaining:
- What each function does
- Function parameters and return values
- Example use cases
- Important notes for beginners

## Learning Path

1. **Start with Frontend**:
   - Read [App.js](../frontend/src/App.js) to understand data flow
   - Look at [ImageUpload.js](../frontend/src/components/ImageUpload.js) to see file handling
   - Check [ResultsDisplay.js](../frontend/src/components/ResultsDisplay.js) for UI structure

2. **Move to Backend**:
   - Read [main.py](../backend/main.py) to understand API setup
   - Study [analyze.py](../backend/routes/analyze.py) to see request handling
   - Review [disease_detector.py](../backend/ml_model/disease_detector.py) for ML logic

3. **Advanced Topics**:
   - Database integration in [farmers.py](../backend/routes/farmers.py)
   - Multi-language support in [useTranslations.js](../frontend/src/hooks/useTranslations.js)
   - Voice output in [VoiceOutput.js](../frontend/src/components/VoiceOutput.js)

## Key Features Explained

### Image Upload (Frontend)
```javascript
// Located in: ImageUpload.js
- Click to upload or drag-drop
- File validation (type and size)
- Image preview
- Loading indicator
```

### Disease Detection (Backend)
```python
# Located in: disease_detector.py
- Image analysis
- Disease classification
- Confidence scoring
- Severity determination
```

### Multi-Language Support
```javascript
// Located in: useTranslations.js
- English, Hindi, Kannada
- Easy to add more languages
- Real-time language switching
```

### Voice Output
```javascript
// Located in: VoiceOutput.js
- Web Speech API
- Multiple languages
- Accessible UI button
```

### Offline Caching
```javascript
// Located in: App.js
- localStorage for cached results
- Automatic fallback when offline
- Transparent to user
```
