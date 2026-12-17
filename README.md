# Weather API

A simple weather API built with **FastAPI** and **Visual Crossing API**. It retrieves current weather information for a given city and uses **Redis** for response caching.

## Features

- Retrieve current weather by city.
- Display temperature, weather conditions, humidity, and wind speed.
- Redis-backed response caching.
- 5-minute cache expiration.
- Custom error handling for unsuccessful requests.
- Automated tests using Pytest and mocking.

## Tech Stack

- **Python**
- **FastAPI** – API framework.
- **Visual Crossing** – Weather data provider.
- **Requests** – HTTP requests.
- **Redis** – Response caching.
- **Docker** – Redis container.
- **Pytest** – Automated testing.

## Project Structure

```text
weather-api/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── weather.py
│   └── exceptions.py
├── tests/
│   └── test_weather.py
├── .gitignore
└── requirements.txt
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/fareasy/weather-api.git
cd weather-api
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start Redis using Docker

Make sure Docker is running, then execute:

```bash
docker run --name weather-redis -p 6379:6379 -d redis
```

Verify that Redis is running:

```bash
docker exec -it weather-redis redis-cli ping
```

Expected response:

```text
PONG
```

### 5. Run the application

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Usage

### Get Current Weather

**Endpoint:**
```http
GET /weather?city={city}
```

**Example request:**
```http
GET /weather?city=Surabaya
```

**Example response:**

```json
{
    "city": "Surabaya, East Java, Indonesia",
    "temp": 30,
    "conditions": "Partially cloudy",
    "humidity": 75,
    "wind": 12
}
```

### Interactive API Documentation

FastAPI provides interactive API documentation at:

```text
http://127.0.0.1:8000/docs
```

## Caching

The application uses `redis-fastapi` to cache weather API responses.

- **Cache duration:** 300 seconds (5 minutes).
- **Eviction group:** `weather`.

Repeated requests with the same parameters can use cached responses instead of making another request to the weather provider.

## Error Handling

The API handles several types of errors:

| HTTP Status | Description |
|---|---|
| 404 | City not found |
| 422 | Missing or empty city parameter |
| 502 | Weather service or response error |
| 504 | Weather API request timeout |

## Running Tests

Run the test suite from the project root:

```bash
python -m pytest -v
```

The tests cover:

- Successful weather data retrieval.
- Request timeout handling.
- HTTP 404 errors.
- HTTP 500 errors.
- Invalid API responses.
- Invalid JSON responses.

## Acknowledgements

- [Visual Crossing Weather API](https://www.visualcrossing.com/weather-api/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [Redis](https://redis.io/)
- [roadmap.sh](https://roadmap.sh/projects/weather-api-wrapper-service)
