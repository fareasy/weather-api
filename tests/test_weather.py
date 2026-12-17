from unittest.mock import patch, MagicMock
from app.weather import get_weather
from app.exceptions import WeatherTimeoutError,WeatherNotFoundError,WeatherServiceError,WeatherResponseError
import requests
import pytest
import json

def test_get_weather_success():
    with patch("app.weather.requests.get") as mock_get:
        mock_response=MagicMock()
        mock_response.json.return_value={
            "resolvedAddress": "Surabaya, East Java, Indonesia",
            "currentConditions":{
                "temp": 30,
                "conditions":"Partially Cloudy",
                "humidity":75,
                "windspeed":12
            }
        }
        mock_get.return_value = mock_response
        result = get_weather("Surabaya")
        assert result["temp"]==30
        assert result["conditions"]=="Partially Cloudy"
        assert result["humidity"]==75
        assert result["wind"]==12
        mock_get.assert_called_once()
        assert mock_get.call_args.kwargs["timeout"] == (3, 10)

def test_get_weather_timeout():
    with patch("app.weather.requests.get") as mock_get:
        mock_get.side_effect = requests.exceptions.Timeout
        with pytest.raises(WeatherTimeoutError):
            get_weather("Surabaya")

def test_get_weather_404():
    with patch("app.weather.requests.get") as mock_get:
        mock_http_response = MagicMock()
        mock_http_response.status_code = 404
        mock_response = MagicMock()
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError(
            "404 Client Error", response=mock_http_response
            )
        mock_get.return_value = mock_response
        with pytest.raises(WeatherNotFoundError):
            get_weather("Monexistencityy")

def test_get_weather_500():
    with patch("app.weather.requests.get") as mock_get:
        mock_http_response = MagicMock()
        mock_http_response.status_code = 500
        mock_response = MagicMock()
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError(
            "500 Client Error", response=mock_http_response
            )
        mock_get.return_value = mock_response
        with pytest.raises(WeatherServiceError):
            get_weather("Monexistencityy")

def test_get_weather_invalid_response():
    with patch("app.weather.requests.get") as mock_get:
            mock_response=MagicMock()
            mock_response.json.return_value={
                "resolvedAddress": "Surabaya, East Java, Indonesia",
                "currentConditions":{
                    "temp": 30,
                    "conditions":"Partially Cloudy",
                    "humidity":75,
                    #missing wind speed
                }
            }
            mock_get.return_value = mock_response
            with pytest.raises(WeatherResponseError):
                get_weather("Surabaya")

def test_get_weather_invalid_json():
    with patch("app.weather.requests.get") as mock_get:
        mock_json_response=MagicMock()
        mock_json_response.json.side_effect=json.JSONDecodeError(
"Invalid JSON", "invalid content", 0
)
        mock_get.return_value = mock_json_response
        with pytest.raises(WeatherResponseError):
            get_weather("Surabaya")