from flask import Blueprint, request, jsonify
from utils.planner_logic import generate_activity_recommendations

planner_routes = Blueprint("planner_routes", __name__)


@planner_routes.route("/recommendations", methods=["POST"])
def get_recommendations():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON request body is required."}), 400

    weather_data = data.get("weather_data")
    preferences = data.get("preferences")

    if not isinstance(weather_data, dict):
        return jsonify({"error": "weather_data must be a JSON object."}), 400

    if not isinstance(preferences, dict):
        return jsonify({"error": "preferences must be a JSON object."}), 400

    try:
        recommendations = generate_activity_recommendations(
            weather_data,
            preferences
        )

        return jsonify({
            "weather": weather_data,
            "preferences": preferences,
            "recommendations": recommendations
        }), 200

    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400