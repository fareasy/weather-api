class WeatherAPIError(Exception):
    pass

class WeatherNotFoundError(WeatherAPIError):
    pass

class WeatherTimeoutError(WeatherAPIError):
    pass

class WeatherServiceError(WeatherAPIError):
    pass

class WeatherResponseError(WeatherAPIError):
    pass