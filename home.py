import streamlit as st

# ==========================================================
# HERO SECTION
# ==========================================================

st.markdown(
    """
    <div style='text-align:center; padding:30px 10px;'>
        <h1 style='color:#4CAF50;'>Air Health Risk Predictor</h1>
        <h4>Predict health risks using real-time weather and air quality data.</h4>
        
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

# ==========================================================
# ABOUT
# ==========================================================

st.subheader("📖 About")

st.write(
    """
This application predicts the **Health Risk Category** of a selected city using
live weather and air quality information. The collected environmental data is
processed by a trained Machine Learning model to estimate the current health risk.
"""
)

st.divider()

# ==========================================================
# FEATURES
# ==========================================================

st.subheader("✨ Features")

col1, col2 = st.columns(2)

with col1:
    st.success("🌦 Live Weather Data")
    st.success("🌫 Air Quality Monitoring")
    st.success("🤖 AI-Based Prediction")

with col2:
    st.success("📊 Interactive Dashboard")
    st.success("💡 Health Recommendations")
    st.success("📄 Download PDF Report")

st.divider()

# ==========================================================
# HOW IT WORKS
# ==========================================================

st.subheader("⚙️ How It Works")

st.markdown(
    """
1.  Select a city from the **Prediction** page.
2.  Fetch live weather and air quality data.
3.  Predict the Health Risk using the ML model.
4.  View the dashboard with weather details, charts, and recommendations.
"""
)


# ==========================================================
# HEALTH RISK LEVELS
# ==========================================================

st.subheader("🚦 Health Risk Levels")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.success("🟢 Low")

with c2:
    st.info("🟡 Moderate")

with c3:
    st.warning("🟠 High")

with c4:
    st.error("🔴 Severe")