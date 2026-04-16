import os
import joblib

_model = None
_vectorizer = None


def _load_model():
    global _model, _vectorizer
    if _model is None or _vectorizer is None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.join(base_dir, "..", "models", "severity_model.pkl")
        vectorizer_path = os.path.join(base_dir, "..", "models", "vectorizer.pkl")
        dataset_model_path = os.path.join(base_dir, "..", "datasets", "severity_model.pkl")
        dataset_vectorizer_path = os.path.join(base_dir, "..", "datasets", "vectorizer.pkl")

        if os.path.exists(dataset_model_path) and os.path.exists(dataset_vectorizer_path):
            model_path = dataset_model_path
            vectorizer_path = dataset_vectorizer_path

        _model = joblib.load(model_path)
        _vectorizer = joblib.load(vectorizer_path)


def predict_severity_with_metrics(text: str):
    _load_model()
    vector = _vectorizer.transform([text])
    probs = _model.predict_proba(vector)[0]

    classes = list(_model.classes_)
    pred_index = probs.argmax()

    prediction = classes[pred_index]
    confidence = float(probs[pred_index])
    margin = float(sorted(probs, reverse=True)[0] - sorted(probs, reverse=True)[1])

    return {
        "prediction": prediction,
        "confidence": round(confidence, 3),
        "margin": round(margin, 3)
    }


# ✅ BACKWARD‑COMPATIBLE ALIAS (CRITICAL FIX)
def predict_severity(text: str):
    return predict_severity_with_metrics(text)["prediction"]