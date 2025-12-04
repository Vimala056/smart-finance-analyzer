import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

MODEL_PATH = "models/category_model.pkl"
VEC_PATH = "models/vectorizer.pkl"

class Categorizer:
    def __init__(self):
        self.vectorizer = None
        self.model = None

    def train(self, texts, labels):
        """Train a simple ML classifier using TF-IDF + Logistic Regression"""
        self.vectorizer = TfidfVectorizer(stop_words="english")
        X = self.vectorizer.fit_transform(texts)

        self.model = LogisticRegression(max_iter=200)
        self.model.fit(X, labels)

    def predict(self, text):
        """Predict category for a new expense description"""
        if not self.model or not self.vectorizer:
            raise Exception("Model not loaded or trained")

        X = self.vectorizer.transform([text])
        return self.model.predict(X)[0]

    def save_model(self):
        joblib.dump(self.model, MODEL_PATH)
        joblib.dump(self.vectorizer, VEC_PATH)

    def load_model(self):
        self.model = joblib.load(MODEL_PATH)
        self.vectorizer = joblib.load(VEC_PATH)