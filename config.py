import os
from dotenv import load_dotenv

# ==========================================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================================

load_dotenv()

# ==========================================================
# API CONFIGURATION
# ==========================================================

# OpenWeather API Key (Stored in .env)
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

# OpenWeather API Endpoints
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"

AIR_QUALITY_URL = "https://api.openweathermap.org/data/2.5/air_pollution"

GEOCODING_URL = "https://api.openweathermap.org/geo/1.0/direct"

# ==========================================================
# PROJECT PATHS
# ==========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODELS_DIR = os.path.join(BASE_DIR, "models")

ASSETS_DIR = os.path.join(BASE_DIR, "assets")

# ==========================================================
# MODEL FILES
# ==========================================================

MODEL_PATH = os.path.join(MODELS_DIR, "health_risk_model.pkl")

SCALER_PATH = os.path.join(MODELS_DIR, "scaler.pkl")

LABEL_ENCODER_PATH = os.path.join(MODELS_DIR, "label_encoder.pkl")

FEATURE_COLUMNS_PATH = os.path.join(MODELS_DIR, "feature_columns.pkl")

# ==========================================================
# APP CONFIGURATION
# ==========================================================

APP_TITLE = "🌍 Air Health Risk Predictor"

APP_ICON = "🌿"

APP_LAYOUT = "wide"

# ==========================================================
# HEALTH RISK COLORS
# ==========================================================

RISK_COLORS = {
    "Low": "#22C55E",        # Green
    "Moderate": "#FACC15",   # Yellow
    "High": "#F97316",       # Orange
    "Severe": "#EF4444"      # Red
}

# ==========================================================
# CHART COLORS
# ==========================================================

POLLUTANT_COLORS = {
    "PM2.5": "#EF4444",
    "PM10": "#F97316",
    "CO": "#3B82F6",
    "NO₂": "#8B5CF6",
    "SO₂": "#10B981",
    "O₃": "#F59E0B"
}

# ==========================================================
# DEFAULT SETTINGS
# ==========================================================

DEFAULT_CITY = "Chennai"

MAX_CITY_RESULTS = 5