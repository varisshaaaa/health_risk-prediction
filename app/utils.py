import requests
import os

# OpenWeatherMap API configuration
API_KEY = os.getenv("OPENWEATHER_API_KEY", "65fddd647c737e3e1150b146c2c9defa")
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"


def fetch_weather_data(city: str):
    """
    Fetch weather data from OpenWeatherMap API for a given city.
    
    Args:
        city: Name of the city
        
    Returns:
        dict: Weather data including temperature, humidity, wind speed, and air quality factors
    """
    try:
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"  # Get temperature in Celsius
        }
        
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        
        data = response.json()
        
        # Extract relevant weather data
        weather_data = {
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "wind_speed": data["wind"]["speed"] * 3.6,  # Convert m/s to km/h
            "pressure": data["main"]["pressure"],
            "city": data["name"],
            "country": data["sys"]["country"]
        }
        
        return weather_data
        
    except requests.exceptions.RequestException as e:
        raise Exception(f"Error fetching weather data: {str(e)}")


def fetch_air_quality_data(city: str):
    """
    Fetch air quality data from OpenWeatherMap API.
    
    Args:
        city: Name of the city
        
    Returns:
        dict: Air quality factors (PM2.5, PM10, NO2, SO2, O3, CO)
    """
    try:
        # First get coordinates for the city
        geo_url = "http://api.openweathermap.org/geo/1.0/direct"
        geo_params = {"q": city, "limit": 1, "appid": API_KEY}
        
        geo_response = requests.get(geo_url, params=geo_params)
        geo_response.raise_for_status()
        geo_data = geo_response.json()
        
        if not geo_data:
            raise Exception(f"City '{city}' not found")
        
        lat = geo_data[0]["lat"]
        lon = geo_data[0]["lon"]
        
        # Get air quality data
        air_url = "http://api.openweathermap.org/data/2.5/air_pollution"
        air_params = {"lat": lat, "lon": lon, "appid": API_KEY}
        
        air_response = requests.get(air_url, params=air_params)
        air_response.raise_for_status()
        air_data = air_response.json()
        
        components = air_data["list"][0]["components"]
        
        air_quality = {
            "pm2_5": components.get("pm2_5", 0),
            "pm10": components.get("pm10", 0),
            "no2": components.get("no2", 0),
            "so2": components.get("so2", 0),
            "o3": components.get("o3", 0),
            "co": components.get("co", 0)
        }
        
        return air_quality
        
    except requests.exceptions.RequestException as e:
        raise Exception(f"Error fetching air quality data: {str(e)}")


def preprocess_weather_input(weather_data: dict, air_quality: dict):
    """
    Preprocess weather and air quality data for ML model input.
    
    Args:
        weather_data: Dictionary containing weather information
        air_quality: Dictionary containing air quality factors
        
    Returns:
        dict: Preprocessed features ready for model prediction
    """
    features = {
        "Temperature": weather_data["temperature"],
        "Humidity": weather_data["humidity"],
        "Wind_Speed": weather_data["wind_speed"],
        "PM2_5": air_quality["pm2_5"],
        "PM10": air_quality["pm10"],
        "NO2": air_quality["no2"],
        "SO2": air_quality["so2"],
        "O3": air_quality["o3"],
        "CO": air_quality["co"]
    }
    
    return features
