# Weather-Based Daily Planner

This project is a microservice-based application that integrates current weather information and user preferences to provide daily activity recommendations. It consists of two main services: the Weather Service and the Planner Service, along with an API Gateway to manage requests.

## Project Structure

```
weather-based-daily-planner
├── services
│   ├── weather-service
│   ├── planner-service
├── gateway
└── docker-compose.yml
```

## Services

### Weather Service
- **Purpose**: Fetches current weather data based on user-provided location.
- **Endpoints**: 
  - `/weather`: Retrieves weather information.

### Planner Service
- **Purpose**: Generates daily activity recommendations based on user preferences and current weather conditions.
- **Endpoints**: 
  - `/recommendations`: Provides activity suggestions based on weather and user preferences.

### API Gateway
- **Purpose**: Acts as a single entry point for clients to interact with the Weather and Planner Services.
- **Routing**: Manages requests to the respective services.

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd weather-based-daily-planner
   ```

2. Install dependencies for each service:
   - For Weather Service:
     ```
     cd services/weather-service
     pip install -r requirements.txt
     ```
   - For Planner Service:
     ```
     cd ../planner-service
     pip install -r requirements.txt
     ```
   - For API Gateway:
     ```
     cd ../gateway
     pip install -r requirements.txt
     ```

## Running the Application

You can run the entire application using Docker. Make sure you have Docker installed, then execute:

```
docker-compose up
```

This command will build and start all services defined in the `docker-compose.yml` file.

## API Endpoints

- **Weather Service**:
  - `GET /weather?city={city}`: Get current weather data for the specified city.

- **Planner Service**:
  - `POST /recommendations`: Submit user preferences and receive activity recommendations.

## Testing

To run tests, navigate to each service directory and execute:

```
pytest
```

## Design Decisions

- The application is designed using a microservice architecture to allow for scalability and independent development of services.
- Flask is used as the web framework for its simplicity and ease of use.

## Known Issues

- Ensure that the external weather API is accessible and functioning correctly.
- User preferences must be validated before processing to avoid errors.

## Future Improvements

- Implement user authentication for personalized recommendations.
- Enhance the recommendation logic with machine learning algorithms.
- Add a frontend interface for better user interaction.