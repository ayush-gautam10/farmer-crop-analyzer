"""
Image analysis API endpoint
Handles crop image uploads and disease detection
"""
from fastapi import APIRouter, UploadFile, File, HTTPException, Query
from fastapi.responses import JSONResponse
import logging
import os
from datetime import datetime
from uuid import uuid4

from ml_model.disease_detector import detector
from utils.file_handler import validate_file, save_upload_file, cleanup_file
from config import settings

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api", tags=["analysis"])

@router.post("/analyze")
async def analyze_crop_image(
    file: UploadFile = File(...),
    language: str = Query("en", description="Language code: en, hi, kn"),
    farmer_id: str = Query(None, description="Optional farmer ID for record keeping")
):
    """
    Analyze crop image and detect diseases
    
    Args:
        file: Image file to analyze
        language: Language for response (en, hi, kn)
        farmer_id: Optional farmer identifier
        
    Returns:
        JSON with disease detection results
    """
    try:
        # Validate file
        file_size = 0
        if hasattr(file, 'size'):
            file_size = file.size
        
        is_valid, error_msg = validate_file(file.filename, file_size)
        if not is_valid:
            raise HTTPException(status_code=400, detail=error_msg)
        
        # Read file content
        file_content = await file.read()
        
        # Validate file size
        if len(file_content) > settings.MAX_FILE_SIZE:
            raise HTTPException(status_code=413, detail="File too large")
        
        logger.info(f"Analyzing image: {file.filename}")
        
        # Perform disease detection
        result = detector.analyze_image(file_content)
        
        # Save to uploads directory for record keeping
        upload_dir = settings.UPLOAD_DIR
        os.makedirs(upload_dir, exist_ok=True)
        filepath = os.path.join(upload_dir, f"{uuid4()}_{file.filename}")
        
        with open(filepath, "wb") as f:
            f.write(file_content)
        
        # Add metadata to result
        result["timestamp"] = datetime.utcnow().isoformat()
        result["image_filename"] = file.filename
        result["language"] = language
        if farmer_id:
            result["farmer_id"] = farmer_id
        
        logger.info(f"Analysis complete: {result['disease_name']}")
        
        return JSONResponse(content=result, status_code=200)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error analyzing image: {str(e)}")
        raise HTTPException(status_code=500, detail="Error analyzing image")

@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "Farmer Crop Analyzer API",
        "version": "1.0.0"
    }

@router.get("/model-info")
async def get_model_info():
    """Get information about the disease detection model"""
    return {
        "model_name": "Plant Disease Detection",
        "version": "1.0.0",
        "diseases": [
            "Early Blight",
            "Late Blight",
            "Powdery Mildew",
            "Leaf Spot",
            "Pest Damage",
            "Nutrient Deficiency",
            "Healthy"
        ],
        "languages_supported": ["en", "hi", "kn"]
    }
