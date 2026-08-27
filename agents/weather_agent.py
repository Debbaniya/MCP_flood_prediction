class WeatherAgent:

    def analyze(self, weather_data):

        rainfall = weather_data.get(
            "rainfall",
            0
        )

        humidity = weather_data.get(
            "humidity",
            0
        )

        if rainfall >= 20:

            risk = "HIGH"

        elif rainfall >= 10:

            risk = "MEDIUM"

        else:

            risk = "LOW"

        return {
            "rainfall": rainfall,
            "humidity": humidity,
            "weather_risk": risk
        }