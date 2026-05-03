"""
Farmer profile management endpoints
"""
from fastapi import APIRouter, HTTPException
from typing import List, Optional
import logging

from models.farmer import FarmerProfile

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api", tags=["farmers"])

# In-memory storage (replace with MongoDB in production)
farmers_db = {}

@router.post("/farmers", response_model=FarmerProfile, status_code=201)
async def create_farmer(farmer: FarmerProfile):
    """
    Create a new farmer profile
    
    Args:
        farmer: Farmer profile data
        
    Returns:
        Created farmer profile with ID
    """
    try:
        from uuid import uuid4
        farmer.farmer_id = str(uuid4())
        farmers_db[farmer.farmer_id] = farmer
        logger.info(f"Farmer created: {farmer.farmer_id}")
        return farmer
    except Exception as e:
        logger.error(f"Error creating farmer: {str(e)}")
        raise HTTPException(status_code=500, detail="Error creating farmer profile")

@router.get("/farmers/{farmer_id}", response_model=FarmerProfile)
async def get_farmer(farmer_id: str):
    """
    Get farmer profile by ID
    
    Args:
        farmer_id: Farmer identifier
        
    Returns:
        Farmer profile
    """
    if farmer_id not in farmers_db:
        raise HTTPException(status_code=404, detail="Farmer not found")
    return farmers_db[farmer_id]

@router.put("/farmers/{farmer_id}", response_model=FarmerProfile)
async def update_farmer(farmer_id: str, farmer_update: FarmerProfile):
    """
    Update farmer profile
    
    Args:
        farmer_id: Farmer identifier
        farmer_update: Updated farmer data
        
    Returns:
        Updated farmer profile
    """
    if farmer_id not in farmers_db:
        raise HTTPException(status_code=404, detail="Farmer not found")
    
    farmer_update.farmer_id = farmer_id
    farmers_db[farmer_id] = farmer_update
    logger.info(f"Farmer updated: {farmer_id}")
    return farmer_update

@router.get("/farmers", response_model=List[FarmerProfile])
async def list_farmers(
    skip: int = 0,
    limit: int = 100,
    state: Optional[str] = None
):
    """
    List all farmers with optional filtering
    
    Args:
        skip: Number of records to skip
        limit: Maximum number of records
        state: Filter by state (optional)
        
    Returns:
        List of farmer profiles
    """
    farmers = list(farmers_db.values())
    
    if state:
        farmers = [f for f in farmers if f.state.lower() == state.lower()]
    
    return farmers[skip:skip + limit]

@router.delete("/farmers/{farmer_id}", status_code=204)
async def delete_farmer(farmer_id: str):
    """
    Delete farmer profile
    
    Args:
        farmer_id: Farmer identifier
    """
    if farmer_id not in farmers_db:
        raise HTTPException(status_code=404, detail="Farmer not found")
    
    del farmers_db[farmer_id]
    logger.info(f"Farmer deleted: {farmer_id}")
