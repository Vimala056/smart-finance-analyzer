import pandas as pd
from src.database import fetch_all_transactions
from src.data_cleaner import DataCleaner
from src.categorizer import Categorizer
from src.predictor import Predictor
from src.anomaly_detector import AnomalyDetector

print("Loading data...")
rows = fetch_all_transactions()
df = pd.DataFrame(rows, columns=["id", "date", "description", "amount", "category"])
df["date"] = pd.to_datetime(df["date"])

cleaner = DataCleaner()
df = cleaner.clean(df)

# ------------------- TRAIN CATEGORIZER (TEXT ML MODEL) -------------------
print("Training categorizer model...")
texts = df["description"]
labels = df["category"]

cat_model = Categorizer()
cat_model.train(texts, labels)
cat_model.save_model()

# ------------------- TRAIN PREDICTOR (MONTHLY SPENDING) -------------------
print("Training predictor model...")
pred = Predictor()
pred.train(df)

# ------------------- TRAIN ANOMALY DETECTOR -------------------
print("Training anomaly detector...")
detector = AnomalyDetector()
detector.train(df)

print("\nAll models trained successfully! 🎉")