"""
Diagnosis history endpoints
"""
from fastapi import APIRouter, HTTPException
from typing import List, Optional
from datetime import datetime
import logging

from models.diagnosis import DiagnosisRecord

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api", tags=["history"])

# In-memory storage (replace with MongoDB in production)
diagnosis_db = {}

@router.post("/diagnoses", response_model=DiagnosisRecord, status_code=201)
async def save_diagnosis(diagnosis: DiagnosisRecord):
    """
    Save a diagnosis record
    
    Args:
        diagnosis: Diagnosis record data
        
    Returns:
        Saved diagnosis record with ID
    """
    try:
        from uuid import uuid4
        diagnosis.diagnosis_id = str(uuid4())
        diagnosis_db[diagnosis.diagnosis_id] = diagnosis
        logger.info(f"Diagnosis saved: {diagnosis.diagnosis_id}")
        return diagnosis
    except Exception as e:
        logger.error(f"Error saving diagnosis: {str(e)}")
        raise HTTPException(status_code=500, detail="Error saving diagnosis")

@router.get("/diagnoses/{diagnosis_id}", response_model=DiagnosisRecord)
async def get_diagnosis(diagnosis_id: str):
    """
    Get a specific diagnosis record
    
    Args:
        diagnosis_id: Diagnosis identifier
        
    Returns:
        Diagnosis record
    """
    if diagnosis_id not in diagnosis_db:
        raise HTTPException(status_code=404, detail="Diagnosis not found")
    return diagnosis_db[diagnosis_id]

@router.get("/farmers/{farmer_id}/diagnoses", response_model=List[DiagnosisRecord])
async def get_farmer_diagnoses(
    farmer_id: str,
    skip: int = 0,
    limit: int = 50,
    crop_type: Optional[str] = None
):
    """
    Get all diagnoses for a specific farmer
    
    Args:
        farmer_id: Farmer identifier
        skip: Number of records to skip
        limit: Maximum number of records
        crop_type: Filter by crop type (optional)
        
    Returns:
        List of diagnosis records
    """
    diagnoses = [
        d for d in diagnosis_db.values() 
        if d.farmer_id == farmer_id
    ]
    
    if crop_type:
        diagnoses = [
            d for d in diagnoses 
            if d.crop_type.lower() == crop_type.lower()
        ]
    
    # Sort by date (newest first)
    diagnoses.sort(key=lambda x: x.analyzed_at, reverse=True)
    
    return diagnoses[skip:skip + limit]

@router.get("/diagnoses", response_model=List[DiagnosisRecord])
async def list_diagnoses(
    skip: int = 0,
    limit: int = 100,
    disease: Optional[str] = None,
    severity: Optional[str] = None
):
    """
    List all diagnoses with optional filtering
    
    Args:
        skip: Number of records to skip
        limit: Maximum number of records
        disease: Filter by disease (optional)
        severity: Filter by severity (optional)
        
    Returns:
        List of diagnosis records
    """
    diagnoses = list(diagnosis_db.values())
    
    if disease:
        diagnoses = [d for d in diagnoses if d.disease_name.lower() == disease.lower()]
    
    if severity:
        diagnoses = [d for d in diagnoses if d.severity.lower() == severity.lower()]
    
    # Sort by date
    diagnoses.sort(key=lambda x: x.analyzed_at, reverse=True)
    
    return diagnoses[skip:skip + limit]

@router.get("/statistics")
async def get_statistics(
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None
):
    """
    Get diagnostic statistics
    
    Args:
        start_date: Filter from date (optional)
        end_date: Filter to date (optional)
        
    Returns:
        Statistics dictionary
    """
    diagnoses = list(diagnosis_db.values())
    
    if start_date:
        diagnoses = [d for d in diagnoses if d.analyzed_at >= start_date]
    
    if end_date:
        diagnoses = [d for d in diagnoses if d.analyzed_at <= end_date]
    
    # Calculate statistics
    total_diagnoses = len(diagnoses)
    healthy_count = sum(1 for d in diagnoses if d.is_healthy)
    diseases = {}
    severity_counts = {}
    
    for diagnosis in diagnoses:
        disease_name = diagnosis.disease_name
        diseases[disease_name] = diseases.get(disease_name, 0) + 1
        
        severity = diagnosis.severity
        severity_counts[severity] = severity_counts.get(severity, 0) + 1
    
    return {
        "total_diagnoses": total_diagnoses,
        "healthy_crops": healthy_count,
        "affected_crops": total_diagnoses - healthy_count,
        "diseases": diseases,
        "severity_distribution": severity_counts,
        "avg_confidence": sum(d.confidence for d in diagnoses) / total_diagnoses if diagnoses else 0
    }
