import os
import sys
import requests
from unittest.mock import patch

# Make the planner service's src folder importable.
sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src"))
)

from app import app


class FakeResponse:
    def __init__(self, data, status_code=200):
        self.data = data
        self.status_code = status_code

    def json(self):
        return self.data

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError("Request failed")


def test_successful_recommendation_request():
    user = {
        "id": "test-user",
        "name": "Test User",
        "preferences": {
            "activities": ["reading", "hiking"],
            "indoor": True,
            "outdoor": True
        }
    }

    weather = {
        "temperature": 20,
        "windspeed": 5,
        "conditions": "Clear"
    }

    with patch("app.requests.get") as mock_get:
        mock_get.side_effect = [
            FakeResponse(user),
            FakeResponse(weather)
        ]

        client = app.test_client()
        response = client.post(
            "/recommendations",
            json={"user_id": "test-user", "city": "Pittsburgh"}
        )

    assert response.status_code == 200
    assert "recommendations" in response.json
    assert response.json["user"]["id"] == "test-user"


def test_missing_json_body():
    client = app.test_client()
    response = client.post("/recommendations")

    assert response.status_code == 400


def test_missing_user_id():
    client = app.test_client()
    response = client.post(
        "/recommendations",
        json={"city": "Pittsburgh"}
    )

    assert response.status_code == 400


def test_missing_city():
    client = app.test_client()
    response = client.post(
        "/recommendations",
        json={"user_id": "test-user"}
    )

    assert response.status_code == 400


def test_nonexistent_user():
    with patch("app.requests.get") as mock_get:
        mock_get.return_value = FakeResponse(
            {"error": "User not found"},
            404
        )

        client = app.test_client()
        response = client.post(
            "/recommendations",
            json={"user_id": "fake-user", "city": "Pittsburgh"}
        )

    assert response.status_code == 404
    assert response.json["error"] == "User not found."


def test_weather_service_failure():
    with patch("app.requests.get") as mock_get:
        mock_get.side_effect = [
            FakeResponse({"id": "test-user", "preferences": {}}),
            requests.ConnectionError("Weather service unavailable")
        ]

        client = app.test_client()
        response = client.post(
            "/recommendations",
            json={"user_id": "test-user", "city": "Pittsburgh"}
        )

    assert response.status_code == 502
    assert "weather information" in response.json["error"].lower()
