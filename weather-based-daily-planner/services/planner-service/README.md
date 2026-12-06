# Weather-Based Daily Planner - Planner Service

## Overview
The Planner Service is a microservice that integrates user preferences with current weather information to provide personalized daily activity recommendations. This service is part of the Weather-Based Daily Planner application.

## Features
- Generates daily activity recommendations based on user preferences.
- Integrates with the Weather Service to fetch current weather data.
- Provides an API endpoint for clients to request activity suggestions.

## Setup Instructions
1. Clone the repository:
   ```
   git clone <repository-url>
   cd weather-based-daily-planner
   ```

2. Navigate to the Planner Service directory:
   ```
   cd services/planner-service
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## API Endpoint
- **POST /recommendations**
  - Request body should include user preferences and location.
  - Returns a list of recommended activities based on the current weather and user preferences.

## Usage Example
To get activity recommendations, send a POST request to the `/recommendations` endpoint with the following JSON body:
```json
{
  "preferences": {
    "indoor": true,
    "outdoor": false,
    "activity_level": "moderate"
  },
  "location": {
    "latitude": 40.4406,
    "longitude": -79.9959
  }
}
```

## License
This project is licensed under the MIT License. See the LICENSE file for details.