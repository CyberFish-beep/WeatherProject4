import os

import requests
from flask import Flask, jsonify, request

app = Flask(__name__)
OPEN_METEO_GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
OPEN_METEO_FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
REQUEST_TIMEOUT = float(os.getenv("WEATHER_REQUEST_TIMEOUT", "8"))

WEATHER_CODES = {
    0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 48: "Depositing rime fog", 51: "Light drizzle",
    53: "Moderate drizzle", 55: "Dense drizzle", 56: "Freezing drizzle",
    57: "Dense freezing drizzle", 61: "Slight rain", 63: "Moderate rain",
    65: "Heavy rain", 66: "Light freezing rain", 67: "Heavy freezing rain",
    71: "Slight snow", 73: "Moderate snow", 75: "Heavy snow",
    77: "Snow grains", 80: "Rain showers", 81: "Moderate rain showers",
    82: "Violent rain showers", 85: "Snow showers", 86: "Heavy snow showers",
    95: "Thunderstorm", 96: "Thunderstorm with hail", 99: "Thunderstorm with heavy hail",
}


def get_coordinates(city=None, latitude=None, longitude=None):
    if latitude is not None and longitude is not None:
        try:
            lat, lon = float(latitude), float(longitude)
        except (TypeError, ValueError):
            raise ValueError("Latitude and longitude must be valid numbers.")
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            raise ValueError("Latitude must be between -90 and 90 and longitude between -180 and 180.")
        return lat, lon, city or "Selected location"

    if not city:
        raise ValueError("Provide a city or both latitude and longitude.")

    response = requests.get(
        OPEN_METEO_GEOCODING_URL,
        params={"name": city, "count": 1, "language": "en", "format": "json"},
        timeout=REQUEST_TIMEOUT,
    )
    response.raise_for_status()
    results = response.json().get("results") or []
    if not results:
        raise LookupError(f"No location found for '{city}'.")
    place = results[0]
    label = ", ".join(part for part in [place.get("name"), place.get("admin1"), place.get("country")] if part)
    return float(place["latitude"]), float(place["longitude"]), label


@app.get("/health")
def health():
    return jsonify({"status": "healthy", "service": "weather-service"})


@app.get("/weather")
def weather():
    city = request.args.get("city", type=str)
    latitude = request.args.get("latitude")
    longitude = request.args.get("longitude")
    try:
        lat, lon, location_name = get_coordinates(city, latitude, longitude)
        response = requests.get(
            OPEN_METEO_FORECAST_URL,
            params={
                "latitude": lat,
                "longitude": lon,
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation,weather_code,wind_speed_10m,wind_direction_10m",
                "timezone": "auto",
            },
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()
        payload = response.json()
        current = payload.get("current")
        if not current:
            return jsonify({"error": "Weather provider returned no current conditions."}), 502
        code = current.get("weather_code")
        return jsonify({
            "location": location_name,
            "latitude": lat,
            "longitude": lon,
            "temperature": current.get("temperature_2m"),
            "feels_like": current.get("apparent_temperature"),
            "windspeed": current.get("wind_speed_10m"),
            "wind_direction": current.get("wind_direction_10m"),
            "humidity": current.get("relative_humidity_2m"),
            "precipitation": current.get("precipitation"),
            "conditions": WEATHER_CODES.get(code, "Unknown conditions"),
            "weather_code": code,
            "is_day": bool(current.get("is_day")),
            "units": {"temperature": "°C", "windspeed": "km/h"},
            "observed_at": current.get("time"),
        }), 200
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    except LookupError as exc:
        return jsonify({"error": str(exc)}), 404
    except requests.RequestException as exc:
        app.logger.warning("Weather provider request failed: %s", exc)
        return jsonify({"error": "Unable to retrieve weather right now. Please try again."}), 502


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)