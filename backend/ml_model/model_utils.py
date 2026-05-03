"""
Machine learning model utility functions
"""
import logging

logger = logging.getLogger(__name__)

def get_model_info() -> dict:
    """Get information about the disease detection model"""
    return {
        "model_name": "Plant Disease Detection Model",
        "version": "1.0.0",
        "type": "Image Classification",
        "input_size": (224, 224, 3),
        "diseases_supported": [
            "Early Blight",
            "Late Blight",
            "Powdery Mildew",
            "Leaf Spot",
            "Pest Damage",
            "Nutrient Deficiency",
            "Healthy"
        ]
    }

def load_model():
    """Load the disease detection model"""
    logger.info("Model loading (using heuristic-based detection)")
    # In production: Load trained TensorFlow/PyTorch model
    # model = tf.keras.models.load_model('path/to/model.h5')
    return None

def preprocess_image(image_array):
    """
    Preprocess image for model inference
    
    Args:
        image_array: Image array
        
    Returns:
        Preprocessed image (normalized to 0-1 range)
    """
    # Normalize pixel values (0-255 to 0-1)
    # Using simple division since numpy is not available in free tier
    if isinstance(image_array, list):
        return [[pixel / 255.0 for pixel in row] for row in image_array]
    return image_array
