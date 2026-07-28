import streamlit as st
import pandas as pd

from utils.weather_api import get_weather_data
from utils.predictor import HealthRiskPredictor
from utils.pdf_report import generate_pdf

# ==========================================================
# LOAD PREDICTOR
# ==========================================================

predictor = HealthRiskPredictor()

# ==========================================================
# PAGE TITLE
# ==========================================================

st.title("Health Risk Category Prediction")

st.write(
    "Enter a city name to predict the health risk using live weather "
    "and air quality data."
)

st.divider()

# ==========================================================
# CITY INPUT
# ==========================================================

# ==========================================================
# CITY SELECTION
# ==========================================================

cities = [
    "Ahmedabad, Gujarat, India",
    "Amritsar, Punjab, India",
    "Aurangabad, Maharashtra, India",
    "Bengaluru, Karnataka, India",
    "Bhopal, Madhya Pradesh, India",
    "Chennai, Tamil Nadu, India",
    "Coimbatore, Tamil Nadu, India",
    "Delhi, Delhi, India",
    "Hyderabad, Telangana, India",
    "Kochi, Kerala, India",
    "Kolkata, West Bengal, India",
    "Madurai, Tamil Nadu, India",
    "Mumbai, Maharashtra, India",
    "Mysuru, Karnataka, India",
    "Pune, Maharashtra, India",
    "Salem, Tamil Nadu, India",
    "Thanjavur, Tamil Nadu, India",
    "Theni, Tamil Nadu, India",
    "Tiruchirappalli, Tamil Nadu, India",
    "Tirunelveli, Tamil Nadu, India",
    "Tiruppur, Tamil Nadu, India",
    "Vellore, Tamil Nadu, India",
    "Visakhapatnam, Andhra Pradesh, India"
]

city = st.selectbox(
    "📍 Search City",
    options=sorted(cities),
    index=None,
    placeholder="Type or select a city..."
)

# ==========================================================
# PREDICT BUTTON
# ==========================================================

if st.button("🔮 Predict Health Risk"):

    if not city:
        st.warning("Please select a city.")
        st.stop()

    with st.spinner("Fetching weather data and predicting..."):

        data, error = get_weather_data(city)

        if error:

            st.error(error)

        else:

            # ======================================================
            # PREDICTION
            # ======================================================

            prediction = predictor.predict(data["features"])

            # Save for Dashboard
            st.session_state.weather_data = data
            st.session_state.prediction = prediction

            # ======================================================
            # RESULT
            # ======================================================

            st.success("✅ Prediction Completed Successfully")

            if prediction == "Low":

                st.success("🟢 LOW RISK")

            elif prediction == "Moderate":

                st.warning("🟡 MODERATE RISK")

            elif prediction == "High":

                st.warning("🟠 HIGH RISK")

            else:

                st.error("🔴 SEVERE RISK")

            st.metric(
                label="Health Risk Category",
                value=prediction
            )

            # ======================================================
            # RECOMMENDATIONS
            # ======================================================

            st.subheader("💡 Health Recommendations")

            if prediction == "Low":

                st.markdown("""
- ✅ Safe for outdoor activities
- ✅ Air quality is good
- ✅ Normal precautions are sufficient
""")

            elif prediction == "Moderate":

                st.markdown("""
- ✅ Sensitive people should reduce prolonged outdoor activity.
- ✅ Drink enough water.
- ✅ Monitor air quality updates.
""")

            elif prediction == "High":

                st.markdown("""
- ⚠️ Wear a face mask.
- ⚠️ Reduce outdoor exercise.
- ⚠️ Stay hydrated.
- ⚠️ Keep windows closed if possible.
""")

            else:

                st.markdown("""
- 🚨 Avoid outdoor activities.
- 🚨 Wear an N95 mask if going outside.
- 🚨 Children and elderly should stay indoors.
- 🚨 Keep doors and windows closed.
""")

            # ======================================================
            # WEATHER DETAILS
            # ======================================================

            st.divider()

            st.subheader("🌦 Current Weather")

            info = data["city_info"]

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("📍 City", info["city"])

            with col2:
                st.metric("🌍 Country", info["country"])

            with col3:
                st.metric("🕒 Local Time", info["local_time"])



            # ======================================================
            # DOWNLOAD PDF REPORT
            # ======================================================

            st.divider()

            st.subheader("📄 Download Report")

            pdf_file = generate_pdf(
                city_info=data["city_info"],
                features=data["features"],
                prediction=prediction
            )

            with open(pdf_file, "rb") as file:

                st.download_button(
                    label="📥 Download Health Risk Report",
                    data=file,
                    file_name="Health_Risk_Report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )