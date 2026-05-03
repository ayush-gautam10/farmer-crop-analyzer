"""
Diagnosis record database model
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class DiagnosisRecord(BaseModel):
    """Crop diagnosis record model"""
    
    # Record Information
    diagnosis_id: Optional[str] = Field(None, description="Unique diagnosis identifier")
    farmer_id: str = Field(..., description="Associated farmer ID")
    
    # Crop Information
    crop_type: str = Field(..., description="Type of crop")
    image_filename: str = Field(..., description="Uploaded image filename")
    
    # Analysis Results
    disease_name: str = Field(..., description="Detected disease name")
    confidence: float = Field(..., ge=0, le=1, description="Confidence score (0-1)")
    severity: str = Field(..., description="Severity level: low, medium, high, critical")
    description: str = Field(..., description="Disease description")
    symptoms: list[str] = Field(default_factory=list, description="List of symptoms")
    treatment: str = Field(..., description="Recommended treatment")
    prevention: str = Field(..., description="Prevention methods")
    
    # Additional Info
    notes: Optional[str] = Field(None, description="Additional notes")
    is_healthy: bool = Field(default=False, description="Whether crop is healthy")
    
    # Metadata
    analyzed_at: datetime = Field(default_factory=datetime.utcnow)
    language: str = Field(default="en", description="Language of analysis")
    
    class Config:
        json_schema_extra = {
            "example": {
                "farmer_id": "farmer_123",
                "crop_type": "tomato",
                "image_filename": "tomato_leaf.jpg",
                "disease_name": "Early Blight",
                "confidence": 0.92,
                "severity": "high",
                "description": "Early blight is a fungal disease affecting tomato plants",
                "symptoms": ["Brown spots on leaves", "Yellow halo around spots"],
                "treatment": "Apply fungicide containing chlorothalonil",
                "prevention": "Ensure good air circulation and avoid overhead watering",
                "language": "en"
            }
        }
