import pytest

from src.utils.planner_logic import generate_activity_recommendations


def test_indoor_and_outdoor_recommendations():
    weather = {
        "temperature": 15.9,
        "windspeed": 19.6,
        "conditions": "Overcast"
    }

    preferences = {
        "activities": ["reading", "hiking"],
        "indoor": True,
        "outdoor": True
    }

    recommendations = generate_activity_recommendations(
        weather, preferences
    )

    activities = [
        item["activity"] for item in recommendations
    ]

    assert "Reading" in activities
    assert "Hiking" in activities


def test_bad_weather_still_allows_indoor_activities():
    weather = {
        "temperature": 8,
        "windspeed": 20,
        "conditions": "Rain"
    }

    preferences = {
        "activities": ["reading", "hiking"],
        "indoor": True,
        "outdoor": True
    }

    recommendations = generate_activity_recommendations(
        weather, preferences
    )

    reading = next(
        item for item in recommendations
        if item["activity"] == "Reading"
    )

    hiking = next(
        item for item in recommendations
        if item["activity"] == "Hiking"
    )

    assert "indoor" in reading["reason"].lower()
    assert "not be suitable" in hiking["reason"].lower()


def test_invalid_weather_data():
    weather = {
        "temperature": "invalid",
        "windspeed": 10,
        "conditions": "Clear"
    }

    preferences = {
        "activities": ["hiking"],
        "indoor": False,
        "outdoor": True
    }

    with pytest.raises(ValueError):
        generate_activity_recommendations(weather, preferences)


def test_fallback_indoor_recommendation():
    weather = {
        "temperature": 20,
        "windspeed": 5,
        "conditions": "Clear"
    }

    preferences = {
        "activities": [],
        "indoor": True,
        "outdoor": False
    }

    recommendations = generate_activity_recommendations(
        weather, preferences
    )

    assert len(recommendations) > 0
