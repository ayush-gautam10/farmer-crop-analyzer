FastAPI Backend for Farmer Crop Analyzer
========================================

A Python-based API server that handles crop disease detection using machine learning.

## Features
- Image upload and analysis
- Plant disease detection with confidence scoring
- Multi-language support
- MongoDB database integration
- Farmer profile management

## Project Structure
```
backend/
├── main.py                 # FastAPI application entry point
├── requirements.txt        # Python dependencies
├── config.py              # Configuration settings
├── models/                # Database models
│   ├── farmer.py          # Farmer profile model
│   └── diagnosis.py       # Diagnosis record model
├── routes/                # API endpoints
│   ├── analyze.py         # Image analysis endpoint
│   ├── farmers.py         # Farmer management endpoints
│   └── history.py         # Diagnosis history endpoints
├── ml_model/              # Machine learning components
│   ├── disease_detector.py # Disease detection logic
│   └── model_utils.py     # ML utility functions
└── utils/                 # Utility modules
    ├── file_handler.py    # File handling utilities
    └── translations.py    # Translation strings
```
