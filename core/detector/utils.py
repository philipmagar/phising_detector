import tldextract
import pandas as pd
import pickle
import os

model = None
model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
try:
    with open(model_path, "rb") as f:
        model = pickle.load(f)
except FileNotFoundError:
    print(f"Warning: Model not found at {model_path}. Please run train_model.py first.")

def extract_features(url):
    features = {}

    # Length of URL
    features['url_length'] = len(url)

    # HTTPS check
    features['has_https'] = 1 if "https" in url else 0

    # Count dots
    features['dot_count'] = url.count('.')

    # Suspicious keywords
    suspicious_keywords = ['login', 'verify', 'bank', 'secure', 'update']
    features['suspicious_words'] = sum(word in url.lower() for word in suspicious_keywords)

    # Domain length
    ext = tldextract.extract(url)
    features['domain_length'] = len(ext.domain)

    return features


def simple_predict(features):
    score = 0

    if features['url_length'] > 75:
        score += 1
    if features['dot_count'] > 3:
        score += 1
    if features['suspicious_words'] > 0:
        score += 1
    if features['has_https'] == 0:
        score += 1

    return "Phishing" if score >= 2 else "Safe"

def ml_predict(url):
    if model is None:
        return "Error", ["Model is not trained. Please run train_model.py first!"]

    features = extract_features(url)
    df = pd.DataFrame([features])
    prediction = model.predict(df)[0]

    result = "Phishing" if prediction == 1 else "Safe"
    reasons = explain_prediction(features)

    return result, reasons
def explain_prediction(features):
    reasons = []

    if features['url_length'] > 75:
        reasons.append("URL is too long")
    if features['dot_count'] > 3:
        reasons.append("Too many dots in URL")
    if features['suspicious_words'] > 0:
        reasons.append("Contains suspicious keywords")
    if features['has_https'] == 0:
        reasons.append("Not using HTTPS")

    return reasons
