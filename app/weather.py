import requests
import json
from app.exceptions import WeatherNotFoundError,WeatherResponseError,WeatherServiceError,WeatherTimeoutError

def get_weather(city):
    # Fetch weather from Visual Crossing
    # Return the weather data
    query=f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{city}?unitGroup=metric&include=current&elements=datetime,temp,humidity,windspeed,conditions"
    try:
        r=requests.get(query, timeout=(3, 10))
        r.raise_for_status()
        try:
            data=r.json()
            return{
                    "city":data["resolvedAddress"],
                    "temp":data["currentConditions"]["temp"],
                    "conditions":data["currentConditions"]["conditions"],
                    "humidity":data["currentConditions"]["humidity"],
                    "wind":data["currentConditions"]["windspeed"]
                }
        except json.JSONDecodeError as e:
            raise WeatherResponseError(f"An error occured: {e}") from e
        except KeyError as e:
            raise WeatherResponseError(f"An error occured: {e}") from e
    except requests.exceptions.HTTPError as e:
        if e.response.status_code==404:
            raise WeatherNotFoundError(f"HTTP error occurred: {e}") from e
        else:
            raise WeatherServiceError(f"HTTP error occurred: {e}") from e
    except requests.exceptions.Timeout as e:
        raise WeatherTimeoutError(f"A timeout occurred: {e}") from e
    except requests.exceptions.RequestException as e:   
        raise WeatherServiceError(f"A request error occurred: {e}") from e