from datetime import date
from typing import Self

import httpx
from pydantic import BaseModel, Field, model_validator


class CurrentWeather(BaseModel):
    time: str
    temperature_2m: float | None
    wind_speed_10m: float | None


class DailyWeather(BaseModel):
    time: list[date] = Field(min_length=1)
    temperature_2m_max: list[float | None]
    temperature_2m_min: list[float | None]
    precipitation_sum: list[float | None]
    precipitation_probability_max: list[float | None]

    @model_validator(mode="after")
    def validate_daily_lengths(self) -> Self:
        expected = len(self.time)
        if any(
            len(values) != expected
            for values in (
                self.temperature_2m_max,
                self.temperature_2m_min,
                self.precipitation_sum,
                self.precipitation_probability_max,
            )
        ):
            raise ValueError("Daily forecast arrays must have matching lengths.")
        return self


class WeatherResponse(BaseModel):
    timezone: str
    current: CurrentWeather
    daily: DailyWeather


def format_value(value: float | None, unit: str) -> str:
    return f"{value}{unit}" if value is not None else "brak danych"


async def fetch_weather(latitude: float, longitude: float) -> str:
    """Fetch current weather and a seven-day forecast from Open-Meteo."""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m",
        "daily": (
            "temperature_2m_max,temperature_2m_min,precipitation_sum,"
            "precipitation_probability_max"
        ),
        "timezone": "auto",
        "forecast_days": 7,
    }

    async with httpx.AsyncClient(timeout=15.0) as client:
        response = await client.get(url, params=params)
        response.raise_for_status()
        weather = WeatherResponse.model_validate(response.json())

    current = weather.current
    lines = [
        f"Strefa czasowa: {weather.timezone}",
        f"Bieżąca pogoda ({current.time}): "
        f"Temperatura: {format_value(current.temperature_2m, '°C')}, "
        f"Wiatr: {format_value(current.wind_speed_10m, ' km/h')}",
        "Prognoza dzienna (w tym dzisiejszy dzień):",
    ]
    daily = weather.daily
    for day, maximum, minimum, precipitation, probability in zip(
        daily.time,
        daily.temperature_2m_max,
        daily.temperature_2m_min,
        daily.precipitation_sum,
        daily.precipitation_probability_max,
        strict=True,
    ):
        lines.append(
            f"{day.isoformat()}: "
            f"temperatura {format_value(minimum, '°C')} do "
            f"{format_value(maximum, '°C')}, "
            f"suma opadów {format_value(precipitation, ' mm')}, "
            f"maksymalne prawdopodobieństwo opadów "
            f"{format_value(probability, '%')}"
        )
    return "\n".join(lines)
