"""
File handling utilities
"""
import os
import shutil
from pathlib import Path
from fastapi import UploadFile
import logging

logger = logging.getLogger(__name__)

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

async def save_upload_file(upload_file: UploadFile, destination: str) -> bool:
    """
    Save uploaded file to destination
    
    Args:
        upload_file: FastAPI UploadFile
        destination: File destination path
        
    Returns:
        True if successful, False otherwise
    """
    try:
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        
        # Save file
        with open(destination, "wb") as buffer:
            shutil.copyfileobj(upload_file.file, buffer)
        
        logger.info(f"File saved: {destination}")
        return True
    except Exception as e:
        logger.error(f"Error saving file: {str(e)}")
        return False

def validate_file(filename: str, file_size: int) -> tuple[bool, str]:
    """
    Validate uploaded file
    
    Args:
        filename: Name of file
        file_size: Size of file in bytes
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    # Check extension
    ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    if ext not in ALLOWED_EXTENSIONS:
        return False, f"File extension '{ext}' not allowed"
    
    # Check file size
    if file_size > MAX_FILE_SIZE:
        return False, f"File size exceeds maximum limit of {MAX_FILE_SIZE / 1024 / 1024:.0f}MB"
    
    return True, ""

def cleanup_file(filepath: str) -> bool:
    """
    Delete a file
    
    Args:
        filepath: Path to file
        
    Returns:
        True if successful, False otherwise
    """
    try:
        if os.path.exists(filepath):
            os.remove(filepath)
            logger.info(f"File deleted: {filepath}")
            return True
    except Exception as e:
        logger.error(f"Error deleting file: {str(e)}")
    return False
