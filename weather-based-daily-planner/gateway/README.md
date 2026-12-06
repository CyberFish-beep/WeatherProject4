# Weather-Based Daily Planner API Gateway

This is the API Gateway for the Weather-Based Daily Planner application. The gateway serves as the entry point for all client requests and routes them to the appropriate services, namely the Weather Service and the Planner Service.

## Project Structure

- **services/**: Contains the microservices for weather data and daily planning.
  - **weather-service/**: Handles weather data retrieval.
  - **planner-service/**: Generates daily activity recommendations based on user preferences and weather data.
  
- **gateway/**: The API Gateway that manages routing and service integration.

## Setup Instructions

1. **Clone the repository**:
   ```
   git clone <repository-url>
   cd weather-based-daily-planner
   ```

2. **Install dependencies**:
   Navigate to the `gateway` directory and install the required packages:
   ```
   cd gateway
   pip install -r requirements.txt
   ```

3. **Run the API Gateway**:
   Execute the following command to start the API Gateway:
   ```
   python src/app.py
   ```

## API Endpoints

- **GET /weather**: Retrieves current weather information based on the specified city.
- **POST /recommendations**: Generates daily activity recommendations based on user preferences and current weather conditions.

## Usage Examples

### Fetch Weather Data
To fetch weather data, send a GET request to the `/weather` endpoint with the required parameters.

### Get Activity Recommendations
To get activity recommendations, send a POST request to the `/recommendations` endpoint with user preferences in the request body.

## Future Improvements

- Implement authentication and authorization for secure access to the API.
- Enhance error handling and logging for better debugging and monitoring.
- Expand the functionality to include more detailed weather forecasts and personalized recommendations.