import os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "datasets")
MODEL_DIR = os.path.join(BASE_DIR, "models")

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)

files = [f for f in os.listdir(DATA_DIR) if f.endswith(".csv")]
frames = []
for filename in files:
    path = os.path.join(DATA_DIR, filename)
    df = pd.read_csv(path)
    if "narrative" in df.columns and "final_severity" in df.columns:
        frames.append(df[["narrative", "final_severity"]])

if not frames:
    raise ValueError("No labeled SAE dataset found in stage2/datasets.")

combined = pd.concat(frames, ignore_index=True).dropna(subset=["narrative", "final_severity"])
combined["narrative"] = combined["narrative"].astype(str).str.strip()
combined["final_severity"] = combined["final_severity"].astype(str).str.strip()

X = combined["narrative"]
y = combined["final_severity"]

vectorizer = TfidfVectorizer(max_features=500, ngram_range=(1, 2))
X_vec = vectorizer.fit_transform(X)

model = LogisticRegression(max_iter=400, solver="liblinear", class_weight="balanced")
model.fit(X_vec, y)

model_path = os.path.join(MODEL_DIR, "severity_model.pkl")
vectorizer_path = os.path.join(MODEL_DIR, "vectorizer.pkl")
joblib.dump(model, model_path)
joblib.dump(vectorizer, vectorizer_path)

dataset_model_path = os.path.join(DATA_DIR, "severity_model.pkl")
dataset_vectorizer_path = os.path.join(DATA_DIR, "vectorizer.pkl")
joblib.dump(model, dataset_model_path)
joblib.dump(vectorizer, dataset_vectorizer_path)

print(f"✅ Stage‑2 severity model trained on {len(combined)} examples")
print(f"Saved model: {model_path}")
print(f"Saved vectorizer: {vectorizer_path}")
print(f"Also saved artifacts to dataset folder: {dataset_model_path}")