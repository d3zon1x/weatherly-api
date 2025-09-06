import httpx
from typing import Optional
from config import settings
from models import CurrentWeatherResponse, ForecastResponse, WeatherRequest
from fastapi import HTTPException

class WeatherService:
    def __init__(self):
        self.api_key = settings.OPENWEATHER_API_KEY
        self.base_url = settings.OPENWEATHER_BASE_URL

    async def get_current_weather(self, city: str, country_code: Optional[str] = None, units: str = "metric") -> CurrentWeatherResponse:
        location = f"{city}"
        if country_code:
            location += f",{country_code}"

        params = {
            "q": location,
            "appid": self.api_key,
            "units": units
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(f"{self.base_url}/weather", params=params)
                response.raise_for_status()
                data = response.json()
                return CurrentWeatherResponse(**data)
            except httpx.HTTPStatusError as e:
                if e.response.status_code == 404:
                    raise HTTPException(status_code=404, detail=f"City '{city}' not found")
                elif e.response.status_code == 401:
                    raise HTTPException(status_code=500, detail="Invalid API key")
                else:
                    raise HTTPException(status_code=500, detail="Weather service unavailable")
            except Exception as e:
                raise HTTPException(status_code=500, detail="Failed to fetch weather data")

    async def get_weather_by_coordinates(self, lat: float, lon: float, units: str = "metric") -> CurrentWeatherResponse:
        params = {
            "lat": lat,
            "lon": lon,
            "appid": self.api_key,
            "units": units
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(f"{self.base_url}/weather", params=params)
                response.raise_for_status()
                data = response.json()
                return CurrentWeatherResponse(**data)
            except httpx.HTTPStatusError as e:
                if e.response.status_code == 401:
                    raise HTTPException(status_code=500, detail="Invalid API key")
                else:
                    raise HTTPException(status_code=500, detail="Weather service unavailable")
            except Exception as e:
                raise HTTPException(status_code=500, detail="Failed to fetch weather data")

    async def get_5_day_forecast(self, city: str, country_code: Optional[str] = None, units: str = "metric") -> ForecastResponse:
        location = f"{city}"
        if country_code:
            location += f",{country_code}"

        params = {
            "q": location,
            "appid": self.api_key,
            "units": units
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(f"{self.base_url}/forecast", params=params)
                response.raise_for_status()
                data = response.json()
                return ForecastResponse(**data)
            except httpx.HTTPStatusError as e:
                if e.response.status_code == 404:
                    raise HTTPException(status_code=404, detail=f"City '{city}' not found")
                elif e.response.status_code == 401:
                    raise HTTPException(status_code=500, detail="Invalid API key")
                else:
                    raise HTTPException(status_code=500, detail="Weather service unavailable")
            except Exception as e:
                raise HTTPException(status_code=500, detail="Failed to fetch forecast data")

    def get_weather_icon_url(self, icon_code: str) -> str:
        return f"https://openweathermap.org/img/wn/{icon_code}@2x.png"

    def celsius_to_fahrenheit(self, celsius: float) -> float:
        return (celsius * 9/5) + 32

    def format_weather_description(self, description: str) -> str:
        return description.title()

weather_service = WeatherService()
