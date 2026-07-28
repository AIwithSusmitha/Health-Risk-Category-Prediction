import requests
from config import WEATHER_API_KEY

# WeatherAPI Endpoints
SEARCH_URL = "http://api.weatherapi.com/v1/search.json"
CURRENT_URL = "http://api.weatherapi.com/v1/current.json"


def get_weather_data(city):
    """
    Fetch weather and air quality data using WeatherAPI.

    Flow:
    1. Search city
    2. Get latitude & longitude
    3. Fetch current weather using coordinates
    """

    try:

        # ==========================================
        # STEP 1 : Search City
        # ==========================================

        search_params = {
            "key": WEATHER_API_KEY,
            "q": city
        }

        search_response = requests.get(
            SEARCH_URL,
            params=search_params,
            timeout=10
        )

        if search_response.status_code != 200:
            return None, "Unable to search city."

        search_data = search_response.json()

        if len(search_data) == 0:
            return None, "City not found."

        # Take first matching city
        location = search_data[0]

        lat = location["lat"]
        lon = location["lon"]

        # ==========================================
        # STEP 2 : Current Weather
        # ==========================================

        current_params = {
            "key": WEATHER_API_KEY,
            "q": f"{lat},{lon}",
            "aqi": "yes"
        }

        response = requests.get(
            CURRENT_URL,
            params=current_params,
            timeout=10
        )

        if response.status_code != 200:
            return None, "Unable to fetch weather data."

        data = response.json()

        current = data["current"]
        air = current["air_quality"]

        # ==========================================
        # FEATURES
        # ==========================================

        features = {

            "temperature_celsius": current["temp_c"],
            "wind_kph": current["wind_kph"],
            "pressure_mb": current["pressure_mb"],
            "precip_mm": current["precip_mm"],
            "humidity": current["humidity"],
            "cloud": current["cloud"],
            "visibility_km": current["vis_km"],
            "uv_index": current["uv"],

            "air_quality_Carbon_Monoxide": air["co"],
            "air_quality_Ozone": air["o3"],
            "air_quality_Nitrogen_dioxide": air["no2"],
            "air_quality_Sulphur_dioxide": air["so2"],
            "air_quality_PM2.5": air["pm2_5"],
            "air_quality_PM10": air["pm10"],
        }

        # ==========================================
        # CITY INFORMATION
        # ==========================================

        city_info = {

            "city": data["location"]["name"],
            "region": data["location"]["region"],
            "country": data["location"]["country"],
            "latitude": data["location"]["lat"],
            "longitude": data["location"]["lon"],
            "local_time": data["location"]["localtime"],
        }

        return {
            "city_info": city_info,
            "features": features
        }, None

    except Exception as e:
        return None, str(e)