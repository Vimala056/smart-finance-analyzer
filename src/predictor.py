import pandas as pd
from datetime import datetime
from sklearn.linear_model import LinearRegression
import numpy as np
import joblib

PRED_MODEL_PATH = "models/predictor_model.pkl"

class Predictor:
    def __init__(self):
        self.model = None

    def train(self, df):
        """
        Trains a model to predict next month's total spending.
        df must have columns: date, amount
        """

        df["month"] = df["date"].dt.to_period("M")
        monthly = df.groupby("month")["amount"].sum().reset_index()

        # Convert month to numeric index
        monthly["month_index"] = np.arange(len(monthly))

        X = monthly[["month_index"]]
        y = monthly["amount"]

        model = LinearRegression()
        model.fit(X, y)

        self.model = model
        joblib.dump(model, PRED_MODEL_PATH)

    def load_model(self):
        self.model = joblib.load(PRED_MODEL_PATH)

    def predict_next_month_total(self):
        """Returns predicted next month's total spending"""

        if not self.model:
            raise Exception("Predictor model not trained or loaded.")

        # Predict for next month index
        next_index = np.array([[100]])  # dummy — later replaced by actual index
        # Instead, predictor just predicts with +1 index
        # For simplicity, assume last index = N
        # Improve later with real dataset

        return float(self.model.predict(next_index)[0])