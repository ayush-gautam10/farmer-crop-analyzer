"""
FastAPI main application entry point
Farmer Crop Health Analyzer Backend
"""
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from config import settings
from routes import analyze, farmers, history

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Manage application lifespan
    Startup and shutdown events
    """
    # Startup
    logger.info("🚀 Farmer Crop Analyzer API Starting...")
    logger.info(f"DEBUG mode: {settings.DEBUG}")
    logger.info(f"Database: {settings.MONGODB_URL}")
    yield
    # Shutdown
    logger.info("🛑 Farmer Crop Analyzer API Shutting Down...")

# Create FastAPI app
app = FastAPI(
    title=settings.API_TITLE,
    description=settings.API_DESCRIPTION,
    version=settings.API_VERSION,
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(analyze.router)
app.include_router(farmers.router)
app.include_router(history.router)

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "service": settings.API_TITLE,
        "version": settings.API_VERSION,
        "status": "running",
        "endpoints": {
            "health": "/api/health",
            "analyze": "/api/analyze",
            "model_info": "/api/model-info",
            "farmers": "/api/farmers",
            "diagnoses": "/api/diagnoses",
            "docs": "/docs",
            "openapi": "/openapi.json"
        }
    }

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": settings.API_TITLE,
        "version": settings.API_VERSION
    }

if __name__ == "__main__":
    import uvicorn
    
    # Run with: python main.py
    # Or use: uvicorn main:app --reload
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level="info"
    )
