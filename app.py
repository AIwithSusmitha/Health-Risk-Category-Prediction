# -*- coding: utf-8 -*-
"""
Health Risk Predictor
Main Application
"""

import streamlit as st
import joblib
from pathlib import Path

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Health Risk Predictor",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# LOAD CSS
# ==========================================

def load_css():
    css_file = Path("style.css")
    if css_file.exists():
        with open(css_file, "r", encoding="utf-8") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )

load_css()

# ==========================================
# LOAD MODELS
# ==========================================

@st.cache_resource
def load_models():

    model_dir = Path("models")

    model = joblib.load(model_dir / "health_risk_model.pkl")
    scaler = joblib.load(model_dir / "scaler.pkl")
    encoder = joblib.load(model_dir / "label_encoder.pkl")
    features = joblib.load(model_dir / "feature_columns.pkl")

    return model, scaler, encoder, features


# ==========================================
# SESSION STATE
# ==========================================

if "model_loaded" not in st.session_state:

    try:

        model, scaler, encoder, features = load_models()

        st.session_state.model = model
        st.session_state.scaler = scaler
        st.session_state.label_encoder = encoder
        st.session_state.feature_columns = features

        st.session_state.model_loaded = True

    except Exception as e:

        st.session_state.model_loaded = False
        st.error(e)

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.image(
            "https://img.icons8.com/color/96/heart-with-pulse.png",
            width=100
        )

    st.title("Health Risk Category Prediction")
    page = st.radio(

        "Navigation",

        [

            "🏠 Home",

            "🔮 Prediction",

            "📊 Dashboard",

            

        ]

    )

    

    if st.session_state.model_loaded:

        st.success("Model Loaded")

    else:

        st.error("Model Not Loaded")

# ==========================================
# ROUTING
# ==========================================

if page == "🏠 Home":

    exec(open("views/home.py", encoding="utf-8").read())

elif page == "🔮 Prediction":

    exec(open("views/prediction.py", encoding="utf-8").read())

elif page == "📊 Dashboard":

    exec(open("views/dashboard.py", encoding="utf-8").read())

elif page == "ℹ About":

    exec(open("views/about.py", encoding="utf-8").read())

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(

"""
<div class='footer'>

Health Risk Predictor © 2026

Powered by XGBoost • WeatherAPI • Streamlit

</div>
""",

unsafe_allow_html=True

)