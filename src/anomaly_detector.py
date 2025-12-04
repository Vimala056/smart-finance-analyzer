import joblib
import pandas as pd
from sklearn.ensemble import IsolationForest

ANOMALY_MODEL_PATH = "models/anomaly_model.pkl"

class AnomalyDetector:
    def __init__(self):
        self.model = None

    def train(self, df):
        """
        Trains an anomaly detection model.
        df should have a numeric 'amount' column.
        """

        df = df.copy()
        df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
        df = df.dropna(subset=["amount"])

        X = df[["amount"]]

        model = IsolationForest(contamination=0.1, random_state=42)
        model.fit(X)

        self.model = model
        joblib.dump(model, ANOMALY_MODEL_PATH)

    def load_model(self):
        self.model = joblib.load(ANOMALY_MODEL_PATH)

    def detect(self, df):
        """
        Returns rows detected as anomalies.
        """

        if not self.model:
            raise Exception("Anomaly model not trained or loaded.")

        df = df.copy()
        df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
        df = df.dropna(subset=["amount"])

        X = df[["amount"]]
        df["anomaly"] = self.model.predict(X)

        # Isolation Forest marks anomalies as -1
        anomalies = df[df["anomaly"] == -1]
        return anomalies