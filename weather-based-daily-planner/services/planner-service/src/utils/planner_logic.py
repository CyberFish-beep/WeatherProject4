
def generate_activity_recommendations(weather_data, user_preferences):
    """Generate recommendations using preferred activities and weather."""

    weather_data = weather_data or {}
    user_preferences = user_preferences or {}

    try:
        temperature = float(weather_data.get("temperature", 20))
        windspeed = float(weather_data.get("windspeed", 0))
    except (TypeError, ValueError):
        raise ValueError("Weather temperature and windspeed must be numeric.")

    activities = user_preferences.get("activities", [])

    if not isinstance(activities, list):
        raise ValueError("preferences.activities must be a list.")

    # Determine which activities are suitable indoors or outdoors.
    indoor_keywords = (
        "reading", "movie", "movies", "gaming", "cooking",
        "museum", "board game", "painting", "drawing"
    )

    outdoor_keywords = (
        "hiking", "walking", "cycling", "picnic",
        "camping", "running", "gardening", "sports"
    )

    conditions = str(weather_data.get("conditions", "")).lower()

    bad_weather = any(
        word in conditions
        for word in ("rain", "storm", "snow", "fog")
    )

    outdoor_weather_good = (
        10 <= temperature <= 30
        and windspeed <= 30
        and not bad_weather
    )

    recommendations = []

    for activity in activities:
        activity_name = str(activity).strip()

        if not activity_name:
            continue

        normalized = activity_name.lower()

        is_indoor = any(
            keyword in normalized for keyword in indoor_keywords
        )

        is_outdoor = any(
            keyword in normalized for keyword in outdoor_keywords
        )

        if is_indoor and user_preferences.get("indoor", False):
            recommendations.append({
                "activity": activity_name.title(),
                "reason": "This matches your preferred indoor activities."
            })

        elif is_outdoor and user_preferences.get("outdoor", False):
            if outdoor_weather_good:
                recommendations.append({
                    "activity": activity_name.title(),
                    "reason": "The current weather is suitable for this outdoor activity."
                })
            else:
                recommendations.append({
                    "activity": activity_name.title(),
                    "reason": "You enjoy this outdoor activity, but today's weather may not be suitable."
                })

    # Provide general alternatives when no preferred activities match.
    if not recommendations:
        if user_preferences.get("indoor", False):
            recommendations.append({
                "activity": "Visit a museum",
                "reason": "An indoor activity that is not dependent on the weather."
            })

        if user_preferences.get("outdoor", False) and outdoor_weather_good:
            recommendations.append({
                "activity": "Go for a walk",
                "reason": "Current weather conditions are suitable for outdoor activity."
            })

    return recommendations
