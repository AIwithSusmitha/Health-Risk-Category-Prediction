import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.title(" Health Risk Dashboard")

# =====================================================
# CHECK WHETHER PREDICTION EXISTS
# =====================================================

if "weather_data" not in st.session_state or "prediction" not in st.session_state:
    st.warning("⚠️ Please make a prediction first.")
    st.stop()

data = st.session_state.weather_data
prediction = st.session_state.prediction

city = data["city_info"]
features = data["features"]

# =====================================================
# CITY DETAILS
# =====================================================

st.subheader("📍 Location Information")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("City", city["city"])

with col2:
    st.metric("Country", city["country"])

with col3:
    st.metric("Local Time", city["local_time"])

st.divider()

# =====================================================
# WEATHER METRICS
# =====================================================

st.subheader("🌦 Weather Information")

c1, c2, c3, c4 = st.columns(4)

c1.metric("🌡 Temperature", f"{features['temperature_celsius']} °C")
c2.metric("💧 Humidity", f"{features['humidity']} %")
c3.metric("🌬 Wind", f"{features['wind_kph']} km/h")
c4.metric("👁 Visibility", f"{features['visibility_km']} km")

st.divider()

# =====================================================
# AIR QUALITY METRICS
# =====================================================

st.subheader("🌫 Air Quality")

a1, a2, a3 = st.columns(3)

a1.metric("PM2.5", features["air_quality_PM2.5"])
a2.metric("PM10", features["air_quality_PM10"])
a3.metric("CO", features["air_quality_Carbon_Monoxide"])

a4, a5, a6 = st.columns(3)

a4.metric("NO₂", features["air_quality_Nitrogen_dioxide"])
a5.metric("SO₂", features["air_quality_Sulphur_dioxide"])
a6.metric("O₃", features["air_quality_Ozone"])

st.divider()

# =====================================================
# HEALTH RISK
# =====================================================

st.subheader("🏥 Health Risk")

if prediction == "Low":
    score = 20
elif prediction == "Moderate":
    score = 45
elif prediction == "High":
    score = 70
else:
    score = 95

fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=score,
    title={"text": prediction},
    gauge={
        "axis": {"range": [0, 100]},
        "steps": [
            {"range": [0, 25], "color": "green"},
            {"range": [25, 50], "color": "yellow"},
            {"range": [50, 75], "color": "orange"},
            {"range": [75, 100], "color": "red"},
        ],
    },
))

st.plotly_chart(fig, use_container_width=True)

# =====================================================
# BAR CHART
# =====================================================

st.subheader("📈 Pollution Levels")

pollution = pd.DataFrame({

    "Pollutant": [
        "PM2.5",
        "PM10",
        "CO",
        "NO₂",
        "SO₂",
        "O₃"
    ],

    "Value": [

        features["air_quality_PM2.5"],
        features["air_quality_PM10"],
        features["air_quality_Carbon_Monoxide"],
        features["air_quality_Nitrogen_dioxide"],
        features["air_quality_Sulphur_dioxide"],
        features["air_quality_Ozone"]

    ]

})

fig = px.bar(
    pollution,
    x="Pollutant",
    y="Value",
    text="Value"
)

st.plotly_chart(fig, use_container_width=True)

# =====================================================
# RECOMMENDATIONS
# =====================================================

st.subheader("💡 Recommendations")

if prediction == "Low":

    st.success("""
✔ Air quality is good.

✔ Safe for outdoor activities.

✔ Enjoy your day.
""")

elif prediction == "Moderate":

    st.warning("""
✔ Sensitive people should reduce outdoor exposure.

✔ Stay hydrated.

✔ Monitor air quality.
""")

elif prediction == "High":

    st.warning("""
✔ Wear a face mask.

✔ Avoid prolonged outdoor exercise.

✔ Keep windows closed.
""")

else:

    st.error("""
✔ Stay indoors.

✔ Wear an N95 mask.

✔ Avoid outdoor activities.

✔ Children and elderly should remain indoors.
""")