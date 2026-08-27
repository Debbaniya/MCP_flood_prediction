from flood_model import FloodPredictionModel


class FloodPredictionAgent:

    def __init__(self):

        self.model = FloodPredictionModel()

    def calculate_risk(
        self,
        rainfall,
        river_level,
        river_discharge,
        humidity,
        elevation,
        soil_moisture,
        land_cover
    ):

        # Temporary rule-based prediction.
        #
        # Replace this with the trained ML model
        # when your dataset is ready.

        risk_score = 0

        # Rainfall
        if rainfall > 20:
            risk_score += 30

        elif rainfall > 10:
            risk_score += 15

        # River level
        if river_level > 5:
            risk_score += 30

        elif river_level > 4:
            risk_score += 15

        # Discharge
        if river_discharge > 1000:
            risk_score += 20

        # Humidity
        if humidity > 85:
            risk_score += 10

        # Soil moisture
        if soil_moisture > 80:
            risk_score += 10

        if risk_score >= 60:

            risk = "HIGH"

        elif risk_score >= 30:

            risk = "MEDIUM"

        else:

            risk = "LOW"

        probability = min(
            risk_score / 100,
            0.99
        )

        return {
            "risk_score": risk_score,
            "flood_probability": probability,
            "risk_level": risk
        }