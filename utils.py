
from datetime import datetime, timezone
from typing import Dict, Any

def format_timestamp(timestamp: int) -> str:
    dt = datetime.fromtimestamp(timestamp, tz=timezone.utc)
    return dt.strftime("%Y-%m-%d %H:%M:%S UTC")

def get_weather_emoji(weather_main: str) -> str:
    weather_emojis = {
        "Clear": "☀️",
        "Clouds": "☁️",
        "Rain": "🌧️",
        "Drizzle": "🌦️",
        "Thunderstorm": "⛈️",
        "Snow": "❄️",
        "Mist": "🌫️",
        "Fog": "🌫️",
        "Haze": "🌫️",
        "Dust": "💨",
        "Sand": "💨",
        "Ash": "💨",
        "Squall": "💨",
        "Tornado": "🌪️"
    }
    return weather_emojis.get(weather_main, "🌤️")

def categorize_temperature(temp: float, units: str = "metric") -> str:
    if units == "metric":
        if temp >= 30:
            return "hot"
        elif temp >= 20:
            return "warm"
        elif temp >= 10:
            return "cool"
        else:
            return "cold"
    elif units == "imperial":
        if temp >= 86:
            return "hot"
        elif temp >= 68:
            return "warm"
        elif temp >= 50:
            return "cool"
        else:
            return "cold"
    else:
        if temp >= 303:
            return "hot"
        elif temp >= 293:
            return "warm"
        elif temp >= 283:
            return "cool"
        else:
            return "cold"

def calculate_heat_index(temp_f: float, humidity: int) -> float:
    # Calculate heat index (feels like temperature) in Fahrenheit
    if temp_f < 80:
        return temp_f

    hi = 0.5 * (temp_f + 61.0 + ((temp_f - 68.0) * 1.2) + (humidity * 0.094))

    if hi < 80:
        return hi

    # Rothfusz regression for more accurate calculation
    hi = (-42.379 + 2.04901523 * temp_f + 10.14333127 * humidity -
          0.22475541 * temp_f * humidity - 0.00683783 * temp_f * temp_f -
          0.05481717 * humidity * humidity + 0.00122874 * temp_f * temp_f * humidity +
          0.00085282 * temp_f * humidity * humidity - 0.00000199 * temp_f * temp_f * humidity * humidity)

    return round(hi, 1)

def get_wind_direction(degrees: int) -> str:
    directions = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
                 "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]
    idx = round(degrees / 22.5) % 16
    return directions[idx]

def format_weather_summary(weather_data: Dict[str, Any]) -> Dict[str, Any]:
    main = weather_data.get("main", {})
    weather = weather_data.get("weather", [{}])[0]
    wind = weather_data.get("wind", {})

    temp = main.get("temp", 0)
    humidity = main.get("humidity", 0)
    description = weather.get("description", "")
    main_weather = weather.get("main", "")

    return {
        "location": weather_data.get("name", "Unknown"),
        "temperature": f"{temp}°C",
        "feels_like": f"{main.get('feels_like', 0)}°C",
        "description": description.title(),
        "emoji": get_weather_emoji(main_weather),
        "humidity": f"{humidity}%",
        "wind": f"{wind.get('speed', 0)} m/s {get_wind_direction(wind.get('deg', 0))}",
        "category": categorize_temperature(temp),
        "timestamp": format_timestamp(weather_data.get("dt", 0))
    }
