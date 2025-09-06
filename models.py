from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class WeatherMain(BaseModel):
    temp: float
    feels_like: float
    temp_min: float
    temp_max: float
    pressure: int
    humidity: int
    sea_level: Optional[int] = None
    grnd_level: Optional[int] = None

class WeatherCondition(BaseModel):
    id: int
    main: str
    description: str
    icon: str

class WeatherWind(BaseModel):
    speed: float
    deg: int
    gust: Optional[float] = None

class WeatherClouds(BaseModel):
    all: int

class WeatherSys(BaseModel):
    type: Optional[int] = None
    id: Optional[int] = None
    country: str
    sunrise: int
    sunset: int

class WeatherCoord(BaseModel):
    lon: float
    lat: float

class CurrentWeatherResponse(BaseModel):
    coord: WeatherCoord
    weather: List[WeatherCondition]
    base: str
    main: WeatherMain
    visibility: int
    wind: WeatherWind
    clouds: WeatherClouds
    dt: int
    sys: WeatherSys
    timezone: int
    id: int
    name: str
    cod: int

class WeatherRequest(BaseModel):
    city: str
    country_code: Optional[str] = None
    units: Optional[str] = "metric"

class ForecastItem(BaseModel):
    dt: int
    main: WeatherMain
    weather: List[WeatherCondition]
    clouds: WeatherClouds
    wind: WeatherWind
    visibility: int
    pop: float
    dt_txt: str

class ForecastResponse(BaseModel):
    cod: str
    message: int
    cnt: int
    list: List[ForecastItem]
    city: dict
