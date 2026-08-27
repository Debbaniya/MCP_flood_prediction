import numpy as np

from sklearn.ensemble import RandomForestClassifier


class FloodPredictionModel:

    def __init__(self):

        self.model = RandomForestClassifier(
            n_estimators=200,
            random_state=42
        )

        self.trained = False

    def train(self, X, y):

        self.model.fit(X, y)

        self.trained = True

    def predict(self, features):

        if not self.trained:
            raise RuntimeError(
                "Model has not been trained."
            )

        X = np.array(features).reshape(1, -1)

        probability = self.model.predict_proba(X)[0][1]

        prediction = self.model.predict(X)[0]

        return {
            "flood_probability": float(probability),
            "flood_prediction": int(prediction)
        }