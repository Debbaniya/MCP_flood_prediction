class RiverAgent:

    def analyze(self, river_data):

        current = river_data[
            "current_level_m"
        ]

        warning = river_data[
            "warning_level_m"
        ]

        danger = river_data[
            "danger_level_m"
        ]

        if current >= danger:

            risk = "HIGH"

        elif current >= warning:

            risk = "MEDIUM"

        else:

            risk = "LOW"

        return {
            "river_level": current,
            "river_risk": risk
        }