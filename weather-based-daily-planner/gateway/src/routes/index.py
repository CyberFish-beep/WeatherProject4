
from flask import Blueprint, request, jsonify
import requests

gateway_routes = Blueprint("gateway_routes", __name__)

WEATHER_URL = "http://weather-service:5000"
USER_URL = "http://user-preference-service:5000"
PLANNER_URL = "http://planner-service:5000"

TIMEOUT = 10


def forward_request(method, url, **kwargs):
    try:
        response = requests.request(
            method,
            url,
            timeout=TIMEOUT,
            **kwargs
        )

        try:
            result = response.json()
        except ValueError:
            result = {"error": "A service returned an invalid response."}

        return jsonify(result), response.status_code

    except requests.RequestException:
        return jsonify({
            "error": "Unable to communicate with the requested service."
        }), 502


@gateway_routes.get("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "api-gateway"
    }), 200


# WEATHER ENDPOINT

@gateway_routes.get("/weather")
def get_weather():
    city = request.args.get("city")

    if not city:
        return jsonify({"error": "City parameter is required."}), 400

    return forward_request(
        "GET",
        f"{WEATHER_URL}/weather",
        params={"city": city}
    )


# USER CREATION

@gateway_routes.post("/users")
def create_user():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON request body is required."}), 400

    return forward_request(
        "POST",
        f"{USER_URL}/users",
        json=data
    )


# RETRIEVE USER

@gateway_routes.get("/users/<user_id>")
def get_user(user_id):
    return forward_request(
        "GET",
        f"{USER_URL}/users/{user_id}"
    )


# UPDATE USER PREFERENCES

@gateway_routes.put("/users/<user_id>/prefs")
def update_preferences(user_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON request body is required."}), 400

    return forward_request(
        "PUT",
        f"{USER_URL}/users/{user_id}/prefs",
        json=data
    )


# GENERATE RECOMMENDATIONS

@gateway_routes.post("/recommendations")
def get_recommendations():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON request body is required."}), 400

    return forward_request(
        "POST",
        f"{PLANNER_URL}/recommendations",
        json=data
    )
