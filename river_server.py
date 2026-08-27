import requests
from bs4 import BeautifulSoup

from mcp.server.fastmcp import FastMCP


mcp = FastMCP(
    "River MCP Server",
    instructions=(
        "Provides Nepal river water-level and flood-threshold "
        "information using DHM monitoring data."
    )
)


DHM_RIVER_WATCH_URL = "https://dhm.gov.np/hydrology/river-watch"


def get_dhm_river_data():
    """
    Fetch river monitoring information from the
    Department of Hydrology and Meteorology.

    NOTE:
    The DHM website is dynamically populated, so this
    function may need to be adjusted if DHM changes
    its frontend/API.
    """

    response = requests.get(
        DHM_RIVER_WATCH_URL,
        timeout=20,
        headers={
            "User-Agent": "FloodDetectionMCP/1.0"
        }
    )

    response.raise_for_status()

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    rivers = []

    table = soup.find("table")

    if table is None:
        return {
            "error": (
                "DHM River Watch table was not found. "
                "The DHM website may load the data dynamically."
            )
        }

    rows = table.find_all("tr")

    for row in rows[1:]:

        cells = row.find_all(
            ["td", "th"]
        )

        values = [
            cell.get_text(
                strip=True
            )
            for cell in cells
        ]

        if len(values) >= 8:

            rivers.append({
                "station_no": values[0],
                "basin": values[1],
                "station": values[2],
                "district": values[3],
                "water_level_m": values[4],
                "warning_level_m": values[5],
                "danger_level_m": values[6],
                "trend": values[7],
                "status": values[8]
                    if len(values) > 8
                    else ""
            })

    return {
        "source": "DHM Nepal",
        "river_stations": rivers,
        "count": len(rivers)
    }


@mcp.tool()
def get_all_rivers() -> dict:
    """
    Get current river monitoring information
    from Nepal DHM.
    """

    try:

        return get_dhm_river_data()

    except requests.RequestException as e:

        return {
            "error": f"DHM request failed: {str(e)}"
        }


@mcp.tool()
def get_rivers_by_basin(
    basin: str
) -> dict:
    """
    Get current river stations for a particular
    river basin.

    Example:
        Koshi
        Narayani
        Karnali
        Bagmati
    """

    data = get_dhm_river_data()

    if "error" in data:
        return data

    basin = basin.lower()

    results = [
        river
        for river in data["river_stations"]
        if river["basin"].lower() == basin
    ]

    return {
        "source": "DHM Nepal",
        "basin": basin,
        "stations": results,
        "count": len(results)
    }


@mcp.tool()
def get_river_station(
    station_name: str
) -> dict:
    """
    Find a specific river monitoring station.
    """

    data = get_dhm_river_data()

    if "error" in data:
        return data

    station_name = station_name.lower()

    matches = [
        river
        for river in data["river_stations"]
        if station_name in river["station"].lower()
    ]

    if not matches:

        return {
            "error": (
                f"No river station found for "
                f"'{station_name}'"
            )
        }

    return {
        "source": "DHM Nepal",
        "stations": matches
    }


@mcp.tool()
def get_high_risk_rivers() -> dict:
    """
    Return river stations that are above
    warning or danger levels.
    """

    data = get_dhm_river_data()

    if "error" in data:
        return data

    high_risk = []

    for river in data["river_stations"]:

        status = river["status"].lower()

        if (
            "above danger" in status
            or "above warning" in status
        ):

            high_risk.append(river)

    return {
        "source": "DHM Nepal",
        "high_risk_stations": high_risk,
        "count": len(high_risk)
    }


if __name__ == "__main__":

    mcp.run(
        transport="stdio"
    )