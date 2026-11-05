from fastapi import Depends, FastAPI,HTTPException
from app.weather import get_weather
from redis_fastapi import FastAPIRedis, cache, cache_evict, cache_put, default_key_builder
from app.exceptions import WeatherNotFoundError,WeatherResponseError,WeatherServiceError,WeatherTimeoutError

app = FastAPI()
FastAPIRedis(app).lifespan().caching()

@app.get("/weather", dependencies=[Depends(cache(ttl=300, eviction_group="weather"))])
async def read_weather(city:str):
    if city.strip() == "":
        raise HTTPException(status_code=422, detail="Missing city")
    try:
        return get_weather(city)
    except WeatherNotFoundError as e:
        raise HTTPException(status_code=404,detail=str(e))
    except WeatherResponseError as e:
            raise HTTPException(status_code=502,detail=str(e))
    except WeatherServiceError as e:
            raise HTTPException(status_code=502,detail=str(e))
    except WeatherTimeoutError as e:
            raise HTTPException(status_code=504,detail=str(e))