from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import uvicorn

from config import settings
from models import WeatherRequest, CurrentWeatherResponse, ForecastResponse
from weather_service import weather_service

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Weather API powered by OpenWeatherMap"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "message": "Welcome to Weatherly API",
        "version": settings.APP_VERSION,
        "endpoints": {
            "current_weather": "/weather/current",
            "forecast": "/weather/forecast",
            "weather_by_coords": "/weather/coordinates"
        }
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "Weatherly API"}

@app.post("/weather/current", response_model=CurrentWeatherResponse)
async def get_current_weather(weather_request: WeatherRequest):
    return await weather_service.get_current_weather(
        city=weather_request.city,
        country_code=weather_request.country_code,
        units=weather_request.units
    )

@app.get("/weather/current/{city}", response_model=CurrentWeatherResponse)
async def get_current_weather_by_city(
    city: str,
    country_code: Optional[str] = Query(None),
    units: str = Query("metric", description="Temperature units")
):
    return await weather_service.get_current_weather(
        city=city,
        country_code=country_code,
        units=units
    )

@app.get("/weather/coordinates", response_model=CurrentWeatherResponse)
async def get_weather_by_coordinates(
    lat: float = Query(..., description="Latitude"),
    lon: float = Query(..., description="Longitude"),
    units: str = Query("metric", description="Temperature units")
):
    return await weather_service.get_weather_by_coordinates(
        lat=lat,
        lon=lon,
        units=units
    )

@app.post("/weather/forecast", response_model=ForecastResponse)
async def get_weather_forecast(weather_request: WeatherRequest):
    return await weather_service.get_5_day_forecast(
        city=weather_request.city,
        country_code=weather_request.country_code,
        units=weather_request.units
    )

@app.get("/weather/forecast/{city}", response_model=ForecastResponse)
async def get_weather_forecast_by_city(
    city: str,
    country_code: Optional[str] = Query(None),
    units: str = Query("metric", description="Temperature units")
):
    return await weather_service.get_5_day_forecast(
        city=city,
        country_code=country_code,
        units=units
    )

@app.get("/weather/icon/{icon_code}")
async def get_weather_icon_url(icon_code: str):
    return {
        "icon_code": icon_code,
        "icon_url": weather_service.get_weather_icon_url(icon_code)
    }

@app.get("/weather/convert/temperature")
async def convert_temperature(
    temperature: float = Query(..., description="Temperature value"),
    from_unit: str = Query(..., description="Source"),
    to_unit: str = Query(..., description="Target")
):
    if from_unit.lower() == "celsius" and to_unit.lower() == "fahrenheit":
        converted = weather_service.celsius_to_fahrenheit(temperature)
    elif from_unit.lower() == "fahrenheit" and to_unit.lower() == "celsius":
        converted = (temperature - 32) * 5/9
    else:
        raise HTTPException(status_code=400, detail="Unsupported conversion")

    return {
        "original": {"value": temperature, "unit": from_unit},
        "converted": {"value": round(converted, 2), "unit": to_unit}
    }

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
