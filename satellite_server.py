from mcp.server.mcpserver import MCPServer


mcp = MCPServer(
    "Satellite GIS MCP Server",
    instructions="Provides geographic and satellite-derived information for flood detection."
)


@mcp.tool()
def get_elevation(
    latitude: float,
    longitude: float
) -> dict:
    """
    Get elevation information for a location.
    """

    # Demonstration value.
    # Replace with a real DEM API later.

    elevation = 1320

    return {
        "latitude": latitude,
        "longitude": longitude,
        "elevation_m": elevation
    }


@mcp.tool()
def get_land_cover(
    latitude: float,
    longitude: float
) -> dict:
    """
    Get land-cover information.
    """

    # Example only.
    # Replace with satellite/GIS API.

    return {
        "latitude": latitude,
        "longitude": longitude,
        "land_cover": "urban",
        "impervious_surface_percent": 68
    }


@mcp.tool()
def get_flooded_area(
    latitude: float,
    longitude: float
) -> dict:
    """
    Estimate flooded area from satellite data.

    This is a placeholder for a real
    Sentinel-1 or Earth Engine implementation.
    """

    return {
        "latitude": latitude,
        "longitude": longitude,
        "flood_detected": False,
        "flooded_area_km2": 0.0,
        "source": "satellite_placeholder"
    }


@mcp.tool()
def get_gis_features(
    latitude: float,
    longitude: float
) -> dict:
    """
    Return geographic features relevant to flood risk.
    """

    elevation = get_elevation(latitude, longitude)
    land_cover = get_land_cover(latitude, longitude)

    return {
        "latitude": latitude,
        "longitude": longitude,
        "elevation_m": elevation["elevation_m"],
        "land_cover": land_cover["land_cover"],
        "impervious_surface_percent":
            land_cover["impervious_surface_percent"]
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
    