
from flask import Flask, request, jsonify
from uuid import uuid4

app = Flask(__name__)

# Temporary storage for users.
users = {}


@app.get("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "user-preference-service"
    }), 200


@app.post("/users")
def create_user():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON request body is required."}), 400

    name = data.get("name")
    preferences = data.get("preferences")

    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "A valid name is required."}), 400

    if not isinstance(preferences, dict):
        return jsonify({"error": "preferences must be a JSON object."}), 400

    activities = preferences.get("activities", [])

    if not isinstance(activities, list):
        return jsonify({"error": "activities must be a list."}), 400

    user_id = str(uuid4())

    user = {
        "id": user_id,
        "name": name.strip(),
        "preferences": preferences
    }

    users[user_id] = user

    return jsonify({
        "message": "User created successfully.",
        "user": user
    }), 201


@app.get("/users/<user_id>")
def get_user(user_id):
    user = users.get(user_id)

    if user is None:
        return jsonify({"error": "User not found."}), 404

    return jsonify(user), 200


@app.put("/users/<user_id>/prefs")
def update_preferences(user_id):
    user = users.get(user_id)

    if user is None:
        return jsonify({"error": "User not found."}), 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON request body is required."}), 400

    activities = data.get("activities", [])

    if not isinstance(activities, list):
        return jsonify({"error": "activities must be a list."}), 400

    user["preferences"] = data

    return jsonify({
        "message": "Preferences updated successfully.",
        "user": user
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
