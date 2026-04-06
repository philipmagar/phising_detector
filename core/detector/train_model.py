import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import pickle

from utils import extract_features

# Sample dataset (we'll improve later)
data = [
    ("http://secure-login-bank.xyz/verify", 1),
    ("https://google.com", 0),
    ("http://update-paypal-login.com", 1),
    ("https://github.com", 0),
    ("http://verify-account-bank.net", 1),
    ("https://stackoverflow.com", 0),
]

# Convert to dataframe
urls = []
labels = []

for url, label in data:
    features = extract_features(url)
    urls.append(features)
    labels.append(label)

df = pd.DataFrame(urls)
df['label'] = labels

# Split data
X = df.drop("label", axis=1)
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = LogisticRegression()
model.fit(X_train, y_train)

# Save model
with open("detector/model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved!")
