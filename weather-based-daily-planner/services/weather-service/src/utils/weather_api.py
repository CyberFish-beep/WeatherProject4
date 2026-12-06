import requests

def fetch_weather_data(city):
    # Mock implementation for testing
    return {
        "city": city,
        "temperature": 20,
        "condition": "Sunny"
    }

def normalize_weather_data(data):
    weather = data["current_weather"]
    return {
        "temperature": weather["temperature"],
        "windspeed": weather["windspeed"],
        "time": weather["time"]
    }