import os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

# --- Absolute base paths ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "datasets")
MODEL_DIR = os.path.join(BASE_DIR)

DATA_FILE = os.path.join(DATA_DIR, "cdsco_sae_train.csv")
MODEL_FILE = os.path.join(MODEL_DIR, "severity_model.pkl")
VEC_FILE = os.path.join(MODEL_DIR, "vectorizer.pkl")

# --- Ensure model directory exists ---
os.makedirs(MODEL_DIR, exist_ok=True)

def train():
    print("✅ Loading dataset...")
    df = pd.read_csv(DATA_FILE)

    if "narrative" not in df.columns or "final_severity" not in df.columns:
        raise ValueError("Dataset must contain 'narrative' and 'final_severity' columns")

    X = df["narrative"]
    y = df["final_severity"]

    print("✅ Vectorizing text...")
    vectorizer = TfidfVectorizer(max_features=300)
    X_vec = vectorizer.fit_transform(X)

    print("✅ Training model...")
    model = LogisticRegression(max_iter=500)
    model.fit(X_vec, y)

    print("✅ Saving model files...")
    joblib.dump(model, MODEL_FILE)
    joblib.dump(vectorizer, VEC_FILE)

    print("🎉 Stage‑2 severity model trained successfully")
    print("📁 Saved files:")
    print("   ", MODEL_FILE)
    print("   ", VEC_FILE)

if __name__ == "__main__":
    train()