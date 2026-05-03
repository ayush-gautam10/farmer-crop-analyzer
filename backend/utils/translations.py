"""
Translation strings for different languages
"""

translations = {
    "en": {
        "analysis_complete": "Image analysis completed successfully",
        "error_invalid_file": "Invalid file format. Please upload an image.",
        "error_file_too_large": "File size exceeds the maximum limit of 10MB",
        "error_database": "Database error. Please try again later.",
        "farmer_created": "Farmer profile created successfully",
        "farmer_updated": "Farmer profile updated successfully",
        "diagnosis_saved": "Diagnosis record saved successfully"
    },
    "hi": {
        "analysis_complete": "छवि विश्लेषण सफलतापूर्वक पूरा हुआ",
        "error_invalid_file": "अमान्य फ़ाइल प्रारूप। कृपया एक छवि अपलोड करें।",
        "error_file_too_large": "फ़ाइल का आकार 10MB की अधिकतम सीमा से अधिक है",
        "error_database": "डेटाबेस त्रुटि। कृपया बाद में फिर से प्रयास करें।",
        "farmer_created": "किसान प्रोफाइल सफलतापूर्वक बनाया गया",
        "farmer_updated": "किसान प्रोफाइल सफलतापूर्वक अपडेट किया गया",
        "diagnosis_saved": "निदान रिकॉर्ड सफलतापूर्वक सहेजा गया"
    },
    "kn": {
        "analysis_complete": "ಚಿತ್ರ ವಿಶ್ಲೇಷಣೆ ಯಶಸ್ವಿಯಾಗಿ ಪೂರ್ಣಗೊಂಡಿತು",
        "error_invalid_file": "ಅಮಾನ್ಯ ಫೈಲ್ ಫಾರ್ಮ್ಯಾಟ್. ದಯವಿಟ್ಟು ಚಿತ್ರವನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಿ.",
        "error_file_too_large": "ಫೈಲ್ ಗಾತ್ರ 10MB ನ ಗರಿಷ್ಠ ಮಿತಿಯನ್ನು ಮೀರಿದೆ",
        "error_database": "ಡೇಟಾಬೇಸ್ ದೋಷ. ದಯವಿಟ್ಟು ನಂತರ ಪ್ರಯತ್ನಿಸಿ.",
        "farmer_created": "ರೈತ ಪ್ರೊಫೈಲ್ ಯಶಸ್ವಿಯಾಗಿ ರಚಿಸಲಾಗಿದೆ",
        "farmer_updated": "ರೈತ ಪ್ರೊಫೈಲ್ ಯಶಸ್ವಿಯಾಗಿ ಅಪ್‌ಡೇಟ್ ಮಾಡಲಾಗಿದೆ",
        "diagnosis_saved": "ರೋಗನಿರ್ಣಯ ದಾಖಲೆ ಯಶಸ್ವಿಯಾಗಿ ಉಳಿಸಲಾಗಿದೆ"
    }
}

def get_translation(key: str, language: str = "en") -> str:
    """
    Get translated string
    
    Args:
        key: Translation key
        language: Language code (en, hi, kn)
        
    Returns:
        Translated string
    """
    return translations.get(language, {}).get(key, translations["en"].get(key, key))
