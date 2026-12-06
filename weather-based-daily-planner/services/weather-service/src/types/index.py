from typing import TypedDict, List

class WeatherData(TypedDict):
    temperature: float
    windspeed: float
    time: str

class ActivityRecommendation(TypedDict):
    activity: str
    reason: str

class UserPreferences(TypedDict):
    preferred_activities: List[str]
    weather_conditions: List[str]