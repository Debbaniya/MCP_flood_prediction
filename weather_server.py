import os
import requests

from mcp.server.mcpserver import MCPServer


mcp = MCPServer(
    "Weather MCP Server",
    instructions="Provides weather and rainfall information for flood detection."
)


OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")


@mcp.tool()
def get_weather(latitude: float, longitude: float) -> dict:
    """
    Get current weather information for a geographic location.
    """

    if not OPENWEATHER_API_KEY:
        return {
            "error": "OPENWEATHER_API_KEY is not configured"
        }

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "lat": latitude,
        "lon": longitude,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params, timeout=10)

    if response.status_code != 200:
        return {
            "error": f"Weather API error: {response.status_code}"
        }

    data = response.json()

    return {
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "rainfall": data.get("rain", {}).get("1h", 0),
        "weather": data["weather"][0]["description"],
        "wind_speed": data["wind"]["speed"],
        "latitude": latitude,
        "longitude": longitude
    }


@mcp.tool()
def get_rainfall(
    latitude: float,
    longitude: float
) -> dict:
    """
    Return rainfall information for flood prediction.
    """

    weather = get_weather(latitude, longitude)

    if "error" in weather:
        return weather

    rainfall = weather["rainfall"]

    if rainfall < 5:
        risk = "LOW"

    elif rainfall < 20:
        risk = "MEDIUM"

    else:
        risk = "HIGH"

    return {
        "rainfall_mm_per_hour": rainfall,
        "rainfall_risk": risk
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")