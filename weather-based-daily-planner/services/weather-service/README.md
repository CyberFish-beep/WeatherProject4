# Weather-Based Daily Planner - Weather Service

## Overview
The Weather Service is a microservice that provides current weather information based on user requests. It integrates with an external weather API to fetch real-time weather data and serves it to the Planner Service for generating daily activity recommendations.

## Setup Instructions
1. **Clone the repository**:
   ```
   git clone <repository-url>
   cd weather-based-daily-planner/services/weather-service
   ```

2. **Install dependencies**:
   Ensure you have Python 3.7 or higher installed. Then, install the required packages using pip:
   ```
   pip install -r requirements.txt
   ```

3. **Run the service**:
   Start the Flask application:
   ```
   python src/app.py
   ```

   The service will be available at `http://localhost:5000/weather`.

## API Endpoint
- **GET /weather**
  - **Description**: Retrieves current weather information based on the city provided in the query parameters.
  - **Query Parameters**:
    - `city`: The name of the city for which to fetch weather data.
  - **Response**: Returns a JSON object containing the current temperature, wind speed, and other relevant weather details.

## Usage Example
To get the current weather for Pittsburgh, PA, you can make a request like this:
```
GET http://localhost:5000/weather?city=Pittsburgh
```

## Notes
- Ensure that the external weather API is accessible and that you have any necessary API keys configured in the environment.
- This service is designed to work in conjunction with the Planner Service, which utilizes the weather data to provide activity recommendations based on user preferences.