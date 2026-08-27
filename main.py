from agents.weather_agent import WeatherAgent
from agents.river_agent import RiverAgent
from agents.satellite_agent import SatelliteAgent
from agents.flood_prediction_agent import (
    FloodPredictionAgent
)


def main():

    # ----------------------------------
    # Example MCP outputs
    # ----------------------------------

    weather_data = {

        "rainfall": 25,
        "humidity": 90,
        "temperature": 25
    }

    river_data = {

        "current_level_m": 5.4,
        "warning_level_m": 4.0,
        "danger_level_m": 5.0,
        "discharge_m3_s": 1100
    }

    satellite_data = {

        "flood_detected": False,
        "flooded_area_km2": 0
    }

    # ----------------------------------
    # Agents
    # ----------------------------------

    weather_agent = WeatherAgent()

    river_agent = RiverAgent()

    satellite_agent = SatelliteAgent()

    flood_agent = FloodPredictionAgent()

    # ----------------------------------
    # Analyze
    # ----------------------------------

    weather_result = weather_agent.analyze(
        weather_data
    )

    river_result = river_agent.analyze(
        river_data
    )

    satellite_result = satellite_agent.analyze(
        satellite_data
    )

    # ----------------------------------
    # Final prediction
    # ----------------------------------

    result = flood_agent.calculate_risk(

        rainfall=weather_data["rainfall"],

        river_level=
            river_data["current_level_m"],

        river_discharge=
            river_data["discharge_m3_s"],

        humidity=
            weather_data["humidity"],

        elevation=1320,

        soil_moisture=90,

        land_cover="urban"
    )

    print("\n==============================")
    print("       FLOOD DETECTION")
    print("==============================")

    print(
        "Weather Risk:",
        weather_result["weather_risk"]
    )

    print(
        "River Risk:",
        river_result["river_risk"]
    )

    print(
        "Satellite Risk:",
        satellite_result["satellite_risk"]
    )

    print(
        "Flood Probability:",
        result["flood_probability"]
    )

    print(
        "Final Risk:",
        result["risk_level"]
    )

    print("==============================\n")


if __name__ == "__main__":
    main()
