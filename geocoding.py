import requests
from config import WEATHER_API_KEY, GEOCODING_URL


def search_city(city_name, limit=5):
    """
    Search cities using OpenWeather Geocoding API.
    Returns a list of matching cities.
    """

    params = {
        "q": city_name,
        "limit": limit,
        "appid": WEATHER_API_KEY
    }

    try:
        response = requests.get(GEOCODING_URL, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        if not data:
            return []

        results = []

        for city in data:
            results.append({
                "name": city.get("name", ""),
                "state": city.get("state", ""),
                "country": city.get("country", ""),
                "lat": city.get("lat"),
                "lon": city.get("lon"),
                "display": f"{city.get('name', '')}, {city.get('state', '')}, {city.get('country', '')}"
            })

        return results

    except requests.exceptions.RequestException as e:
        print(f"Geocoding API Error: {e}")
        return []