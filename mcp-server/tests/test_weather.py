import httpx
import pytest
import respx
from pydantic import ValidationError

from src.weather import fetch_weather


@pytest.mark.asyncio
@respx.mock
async def test_fetch_weather_returns_current_and_daily_forecast():
    mock_url = "https://api.open-meteo.com/v1/forecast"
    route = respx.get(mock_url).respond(
        status_code=200,
        json={
            "timezone": "Europe/Rome",
            "current": {
                "time": "2026-04-10T12:00",
                "temperature_2m": 15.5,
                "wind_speed_10m": 10.0,
            },
            "daily": {
                "time": ["2026-04-10", "2026-04-11", "2026-04-12"],
                "temperature_2m_max": [17.0, 14.0, 20.0],
                "temperature_2m_min": [8.0, 7.0, 9.0],
                "precipitation_sum": [0.0, 8.5, 0.0],
                "precipitation_probability_max": [10, 90, None],
            },
        },
    )

    result = await fetch_weather(41.9028, 12.4964)

    params = route.calls.last.request.url.params
    assert params["latitude"] == "41.9028"
    assert params["longitude"] == "12.4964"
    assert params["timezone"] == "auto"
    assert params["forecast_days"] == "7"
    assert set(params["daily"].split(",")) == {
        "temperature_2m_max",
        "temperature_2m_min",
        "precipitation_sum",
        "precipitation_probability_max",
    }
    assert "Strefa czasowa: Europe/Rome" in result
    assert "Temperatura: 15.5°C" in result
    assert "Wiatr: 10.0 km/h" in result
    assert (
        "2026-04-11: temperatura 7.0°C do 14.0°C, "
        "suma opadów 8.5 mm, maksymalne prawdopodobieństwo opadów 90.0%"
    ) in result
    assert (
        "2026-04-12: temperatura 9.0°C do 20.0°C, "
        "suma opadów 0.0 mm, maksymalne prawdopodobieństwo opadów brak danych"
    ) in result


@pytest.mark.asyncio
@respx.mock
async def test_fetch_weather_rejects_mismatched_daily_data():
    respx.get("https://api.open-meteo.com/v1/forecast").respond(
        status_code=200,
        json={
            "timezone": "Europe/Rome",
            "current": {
                "time": "2026-04-10T12:00",
                "temperature_2m": 15.5,
                "wind_speed_10m": 10.0,
            },
            "daily": {
                "time": ["2026-04-10", "2026-04-11"],
                "temperature_2m_max": [17.0],
                "temperature_2m_min": [8.0, 7.0],
                "precipitation_sum": [0.0, 8.5],
                "precipitation_probability_max": [10, 90],
            },
        },
    )

    with pytest.raises(ValidationError, match="matching lengths"):
        await fetch_weather(41.9028, 12.4964)


@pytest.mark.asyncio
@respx.mock
async def test_fetch_weather_http_error():
    respx.get("https://api.open-meteo.com/v1/forecast").respond(status_code=500)

    with pytest.raises(httpx.HTTPStatusError):
        await fetch_weather(52.2297, 21.0122)
