import joblib
import pandas as pd

from config import (
    MODEL_PATH,
    SCALER_PATH,
    LABEL_ENCODER_PATH,
    FEATURE_COLUMNS_PATH,
)


class HealthRiskPredictor:

    def __init__(self):

        self.model = joblib.load(MODEL_PATH)
        self.scaler = joblib.load(SCALER_PATH)
        self.label_encoder = joblib.load(LABEL_ENCODER_PATH)
        self.feature_columns = joblib.load(FEATURE_COLUMNS_PATH)

    def predict(self, features):

        # Convert dictionary to DataFrame
        df = pd.DataFrame([features])

        # Arrange columns exactly as training
        df = df[self.feature_columns]

        # Scale
        scaled = self.scaler.transform(df)

        # Predict
        prediction = self.model.predict(scaled)

        # Decode prediction
        category = self.label_encoder.inverse_transform(prediction)[0]

        return category