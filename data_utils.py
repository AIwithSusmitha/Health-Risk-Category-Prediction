# -*- coding: utf-8 -*-
"""
Utility functions for data processing
"""

import pandas as pd
import numpy as np
import joblib
from pathlib import Path

def load_model_files(model_dir="models"):
    """Load all model files"""
    model_path = Path(model_dir) / "health_risk_model.pkl"
    scaler_path = Path(model_dir) / "scaler.pkl"
    label_encoder_path = Path(model_dir) / "label_encoder.pkl"
    features_path = Path(model_dir) / "feature_columns.pkl"
    
    model = joblib.load(model_path)
    scaler = joblib.load(scaler_path)
    label_encoder = joblib.load(label_encoder_path)
    feature_columns = joblib.load(features_path)
    
    return model, scaler, label_encoder, feature_columns

def predict_risk(features, model, scaler, label_encoder):
    """Make prediction from features"""
    scaled_features = scaler.transform(features)
    prediction = model.predict(scaled_features)
    probabilities = model.predict_proba(scaled_features)
    
    category = label_encoder.inverse_transform(prediction)[0]
    confidence = np.max(probabilities) * 100
    
    return category, confidence, probabilities

def get_risk_color(category):
    """Get color for risk category"""
    colors = {
        "Low": "#28a745",
        "Moderate": "#ffc107",
        "High": "#fd7e14",
        "Severe": "#dc3545"
    }
    return colors.get(category, "#6c757d")

def get_risk_emoji(category):
    """Get emoji for risk category"""
    emojis = {
        "Low": "🟢",
        "Moderate": "🟡",
        "High": "🟠",
        "Severe": "🔴"
    }
    return emojis.get(category, "⚪")

def get_risk_description(category):
    """Get description for risk category"""
    descriptions = {
        "Low": "Air quality is good. Low health risk. Enjoy outdoor activities.",
        "Moderate": "Acceptable air quality. Sensitive groups should limit prolonged outdoor exertion.",
        "High": "Unhealthy for sensitive groups. Elderly, children, and those with respiratory conditions should reduce outdoor activities.",
        "Severe": "Health alert. Everyone should avoid outdoor activities. Stay indoors with air purifiers."
    }
    return descriptions.get(category, "")

def get_risk_advice(category):
    """Get advice for risk category"""
    advice = {
        "Low": [
            "🌳 Enjoy outdoor activities",
            "💨 Keep windows open for ventilation",
            "🏃 Perfect for exercise"
        ],
        "Moderate": [
            "😷 Sensitive groups should limit outdoor activities",
            "🏠 Keep windows closed during peak pollution hours",
            "💧 Stay hydrated"
        ],
        "High": [
            "🚶 Avoid outdoor activities if possible",
            "🏠 Keep doors and windows closed",
            "💨 Use air purifiers indoors",
            "😷 Wear N95 mask if going outside"
        ],
        "Severe": [
            "🚫 Avoid all outdoor activities",
            "🏠 Stay indoors with air purifiers",
            "😷 Wear N95 mask at all times if outside",
            "🏥 Seek medical attention if experiencing breathing difficulties"
        ]
    }
    return advice.get(category, [])