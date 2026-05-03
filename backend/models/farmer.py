"""
Farmer profile database model
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field

class FarmerProfile(BaseModel):
    """Farmer profile model"""
    
    # User Information
    farmer_id: Optional[str] = Field(None, description="Unique farmer identifier")
    name: str = Field(..., description="Farmer's name")
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    
    # Location Information
    village: str = Field(..., description="Village name")
    district: str = Field(..., description="District name")
    state: str = Field(..., description="State name")
    
    # Farm Information
    farm_size: Optional[float] = Field(None, description="Farm size in acres")
    primary_crops: list[str] = Field(default_factory=list, description="Crops grown")
    
    # Settings
    language: str = Field(default="en", description="Preferred language")
    phone_notifications: bool = Field(default=False)
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Raj Kumar",
                "email": "raj@example.com",
                "phone": "9876543210",
                "village": "Harohalli",
                "district": "Kanakapura",
                "state": "Karnataka",
                "farm_size": 2.5,
                "primary_crops": ["tomato", "chili", "cotton"],
                "language": "kn"
            }
        }
