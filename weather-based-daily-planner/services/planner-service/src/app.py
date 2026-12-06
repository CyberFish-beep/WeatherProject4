
import os
import requests

from flask import Flask, request, jsonify
from utils.planner_logic import generate_activity_recommendations

app = Flask(__name__)

WEATHER_SERVICE_URL = os.getenv(
    "WEATHER_SERVICE_URL",
    "http://weather-service:5000"
)

USER_SERVICE_URL = os.getenv(
    "USER_SERVICE_URL",
    "http://user-preference-service:5000"
)

REQUEST_TIMEOUT = 10


@app.get("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "planner-service"
    }), 200


@app.post("/recommendations")
def get_recommendations():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON request body is required."}), 400

    user_id = data.get("user_id")
    city = data.get("city")

    if not isinstance(user_id, str) or not user_id.strip():
        return jsonify({"error": "A valid user_id is required."}), 400

    if not isinstance(city, str) or not city.strip():
        return jsonify({"error": "A valid city is required."}), 400

    # Retrieve the user's saved preferences.
    try:
        user_response = requests.get(
            f"{USER_SERVICE_URL}/users/{user_id}",
            timeout=REQUEST_TIMEOUT
        )

        if user_response.status_code == 404:
            return jsonify({"error": "User not found."}), 404

        user_response.raise_for_status()
        user = user_response.json()

    except requests.RequestException:
        app.logger.exception("User Preference Service request failed.")
        return jsonify({
            "error": "Unable to retrieve user preferences."
        }), 502

    # Retrieve current weather.
    try:
        weather_response = requests.get(
            f"{WEATHER_SERVICE_URL}/weather",
            params={"city": city},
            timeout=REQUEST_TIMEOUT
        )

        weather_response.raise_for_status()
        weather_data = weather_response.json()

    except requests.RequestException:
        app.logger.exception("Weather Service request failed.")
        return jsonify({
            "error": "Unable to retrieve weather information."
        }), 502

    # Generate recommendations using both services' data.
    try:
        preferences = user.get("preferences", {})

        recommendations = generate_activity_recommendations(
            weather_data,
            preferences
        )

    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    return jsonify({
        "user": user,
        "weather": weather_data,
        "recommendations": recommendations
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
