import numpy as np
from PIL import Image
import io
import os
import random

# Simple disease detection without PyTorch
# This will work as a mock while you free up space

DISEASE_CLASSES = [
    'Apple___Apple_scab', 'Apple___Black_rot', 'Apple___healthy',
    'Corn___Common_rust', 'Corn___healthy',
    'Grape___Black_rot', 'Grape___healthy',
    'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy',
    'Tomato___Early_blight', 'Tomato___Late_blight', 'Tomato___healthy'
]

def load_model():
    """Mock model loader (no PyTorch needed)"""
    print("✅ Using lightweight mock model")
    return None

def predict_disease(image_bytes, model):
    """Mock disease prediction"""
    # This is a demo version - replace with real model later
    
    # Get file size as simple feature
    image = Image.open(io.BytesIO(image_bytes))
    width, height = image.size
    
    # Random prediction for demo
    predicted_class = random.choice(DISEASE_CLASSES)
    confidence = random.uniform(75, 98)
    
    # Determine status
    if 'healthy' in predicted_class:
        status = 'Healthy'
        treatment = 'No treatment needed. Keep up good practices!'
        prevention = 'Continue regular monitoring and proper irrigation.'
    else:
        status = 'Diseased'
        treatment = 'Consult local agricultural expert for proper treatment.'
        prevention = 'Practice crop rotation and use disease-resistant varieties.'
    
    return {
        'disease': predicted_class.replace('_', ' '),
        'confidence': round(confidence, 2),
        'status': status,
        'treatment': treatment,
        'prevention': prevention
    }