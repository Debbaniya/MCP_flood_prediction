class SatelliteAgent:

    def analyze(self, satellite_data):

        flooded = satellite_data.get(
            "flood_detected",
            False
        )

        flooded_area = satellite_data.get(
            "flooded_area_km2",
            0
        )

        if flooded:

            risk = "HIGH"

        elif flooded_area > 0:

            risk = "MEDIUM"

        else:

            risk = "LOW"

        return {
            "flood_detected": flooded,
            "flooded_area_km2": flooded_area,
            "satellite_risk": risk
        }