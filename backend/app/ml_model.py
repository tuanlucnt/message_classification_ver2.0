import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from app.preprocessor import preprocess_vietnamese

# Load model & vectorizer (đã train sẵn)
vectorizer = joblib.load("app/vectorizer.pkl")
model = joblib.load("app/model.pkl")

LABELS = ["spam", "abusive", "hate_speech", "harassment"]

def predict_ml(text: str) -> dict:
    processed = preprocess_vietnamese(text)
    X = vectorizer.transform([processed])
    probs = model.predict_proba(X)[0]
    pred_labels = model.predict(X)[0]
    
    result = {}
    for i, label in enumerate(LABELS):
        result[label] = {
            "prob": float(probs[i]),
            "predicted": bool(pred_labels[i])
        }
    return result