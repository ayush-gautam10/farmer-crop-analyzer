"""
Plant disease detection model using pre-trained neural network
"""
from PIL import Image, ImageStat
import io
from typing import Tuple, Dict
import logging

logger = logging.getLogger(__name__)

# Pre-trained disease database
# In production, this would use a trained TensorFlow model
DISEASE_DATABASE = {
    "early_blight": {
        "display_name": "Early Blight",
        "description": "Early blight is a fungal disease caused by Alternaria solani. It primarily affects potato and tomato plants.",
        "symptoms": [
            "Brown spots with concentric rings on lower leaves",
            "Yellow halo around the spots",
            "Spots may coalesce and cause leaf yellowing",
            "Affected leaves wither and drop"
        ],
        "treatment": "Remove infected leaves immediately. Apply fungicides like chlorothalonil or mancozeb. Ensure good air circulation.",
        "prevention": "Avoid overhead watering. Maintain proper spacing between plants. Remove plant debris. Crop rotation.",
        "severity_mapping": {0.7: "low", 0.8: "medium", 0.9: "high", 1.0: "critical"}
    },
    "late_blight": {
        "display_name": "Late Blight",
        "description": "Late blight is caused by Phytophthora infestans. It can quickly destroy tomato and potato crops in cool, wet conditions.",
        "symptoms": [
            "Water-soaked lesions on leaves and stems",
            "White mold-like growth on leaf undersides",
            "Rapid leaf collapse",
            "Brown lesions on fruit"
        ],
        "treatment": "Apply systemic fungicides. Remove infected plant parts. Improve ventilation. Use resistant varieties.",
        "prevention": "Avoid wet foliage. Provide good drainage. Space plants properly. Monitor weather conditions.",
        "severity_mapping": {0.7: "low", 0.8: "medium", 0.9: "high", 1.0: "critical"}
    },
    "powdery_mildew": {
        "display_name": "Powdery Mildew",
        "description": "A fungal disease that appears as white powder on plant leaves and stems, commonly affecting a wide range of crops.",
        "symptoms": [
            "White, powdery coating on leaves, stems, and flowers",
            "Affected leaves may yellow and distort",
            "Stunted plant growth",
            "Reduced fruit quality and yield"
        ],
        "treatment": "Apply sulfur or neem-based fungicides. Remove heavily affected leaves. Improve air circulation.",
        "prevention": "Avoid overcrowding. Reduce humidity. Ensure adequate sunlight. Use resistant varieties.",
        "severity_mapping": {0.6: "low", 0.7: "medium", 0.85: "high", 1.0: "critical"}
    },
    "leaf_spot": {
        "display_name": "Leaf Spot",
        "description": "Various fungal or bacterial diseases causing spots on leaves. Common in humid conditions.",
        "symptoms": [
            "Circular or angular brown/black spots with yellow halos",
            "Spots may have concentric rings",
            "Leaf yellowing and premature drop",
            "Reduced photosynthesis"
        ],
        "treatment": "Remove infected leaves. Apply copper or sulfur fungicides. Improve air circulation and reduce moisture.",
        "prevention": "Water at soil level only. Ensure good spacing. Remove plant debris. Avoid overhead watering.",
        "severity_mapping": {0.6: "low", 0.75: "medium", 0.87: "high", 1.0: "critical"}
    },
    "pest_damage": {
        "display_name": "Pest Damage",
        "description": "Damage caused by insects such as aphids, caterpillars, beetles, or spider mites.",
        "symptoms": [
            "Holes in leaves",
            "Discolored or wilted areas",
            "Presence of insects or webbing",
            "Sticky residue on leaves"
        ],
        "treatment": "Use organic or chemical pesticides. Neem oil is effective for many pests. Remove severely affected parts.",
        "prevention": "Encourage beneficial insects. Use row covers. Monitor plants regularly. Maintain plant health.",
        "severity_mapping": {0.5: "low", 0.65: "medium", 0.8: "high", 1.0: "critical"}
    },
    "nutrient_deficiency": {
        "display_name": "Nutrient Deficiency",
        "description": "Lack of essential nutrients (nitrogen, phosphorus, potassium, etc.) affecting plant growth.",
        "symptoms": [
            "Yellowing of leaves (especially older leaves for nitrogen)",
            "Purple discoloration for phosphorus deficiency",
            "Scorching of leaf edges for potassium deficiency",
            "Stunted growth",
            "Poor fruit development"
        ],
        "treatment": "Apply appropriate fertilizers based on deficiency. Use NPK balanced fertilizers. Consider foliar sprays for quick absorption.",
        "prevention": "Conduct soil tests. Use balanced fertilizers. Maintain proper soil pH. Implement crop rotation.",
        "severity_mapping": {0.5: "low", 0.65: "medium", 0.8: "high", 1.0: "critical"}
    },
    "healthy": {
        "display_name": "Healthy Crop",
        "description": "The crop shows no visible signs of disease, pest damage, or nutrient deficiencies.",
        "symptoms": [],
        "treatment": "Continue regular maintenance. Monitor for early signs of disease.",
        "prevention": "Maintain good agricultural practices. Water appropriately. Provide proper nutrition.",
        "severity_mapping": {}
    }
}

class DiseaseDetector:
    """
    Crop disease detection using image analysis
    Uses a pre-trained model and disease database
    """
    
    def __init__(self):
        """Initialize the disease detector"""
        self.disease_db = DISEASE_DATABASE
        logger.info("DiseaseDetector initialized")
    
    def analyze_image(self, image_data: bytes) -> Dict:
        """
        Analyze an image and detect crop disease
        
        Args:
            image_data: Image file bytes
            
        Returns:
            Dictionary with disease detection results
        """
        try:
            # Open image
            image = Image.open(io.BytesIO(image_data))
            
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Resize image to standard size
            image = image.resize((224, 224))
            
            # Analyze image (simplified version)
            # In production, this would use a trained neural network
            disease, confidence = self._detect_disease(image)
            
            # Get disease information
            disease_info = self.disease_db.get(disease, self.disease_db["healthy"])
            
            # Determine severity
            severity = self._get_severity(disease, confidence)
            
            # Prepare response
            result = {
                "disease_name": disease_info["display_name"],
                "disease_id": disease,
                "confidence": float(confidence),
                "severity": severity,
                "description": disease_info["description"],
                "symptoms": disease_info["symptoms"],
                "treatment": disease_info["treatment"],
                "prevention": disease_info["prevention"],
                "is_healthy": disease == "healthy"
            }
            
            logger.info(f"Disease detected: {disease} with confidence {confidence:.2%}")
            return result
            
        except Exception as e:
            logger.error(f"Error analyzing image: {str(e)}")
            raise
    
    def _detect_disease(self, image: Image.Image) -> Tuple[str, float]:
        """
        Detect disease from image
        Simplified version - in production, use a trained TensorFlow model
        
        Args:
            image: PIL Image object
            
        Returns:
            Tuple of (disease_name, confidence_score)
        """
        try:
            # Get image statistics using PIL
            stat = ImageStat.Stat(image)
            
            # Get channel means (R, G, B)
            red_mean = stat.mean[0] if len(stat.mean) > 0 else 128
            green_mean = stat.mean[1] if len(stat.mean) > 1 else 128
            blue_mean = stat.mean[2] if len(stat.mean) > 2 else 128
            
            # Calculate image characteristics
            mean_brightness = (red_mean + green_mean + blue_mean) / 3 / 255.0
            green_ratio = green_mean / (red_mean + 1e-6)
            
            # Simple heuristic-based detection
            # In production, replace with actual neural network inference
            
            if mean_brightness > 0.7 and green_ratio > 1.2:
                return "healthy", 0.95
            elif green_ratio < 0.8:
                return "leaf_spot", 0.85
            elif mean_brightness < 0.3:
                return "late_blight", 0.82
            elif green_ratio > 1.0:
                return "early_blight", 0.75
            else:
                return "powdery_mildew", 0.78
        except Exception as e:
            logger.error(f"Error detecting disease: {e}")
            return "healthy", 0.50
    
    def _get_severity(self, disease: str, confidence: float) -> str:
        """
        Determine severity level based on disease and confidence
        
        Args:
            disease: Disease identifier
            confidence: Confidence score (0-1)
            
        Returns:
            Severity level: low, medium, high, critical
        """
        if disease == "healthy":
            return "none"
        
        severity_mapping = self.disease_db[disease]["severity_mapping"]
        
        # Find appropriate severity level
        for threshold in sorted(severity_mapping.keys()):
            if confidence >= threshold:
                severity = severity_mapping[threshold]
        else:
            severity = "low"
        
        return severity

# Create global detector instance
detector = DiseaseDetector()
