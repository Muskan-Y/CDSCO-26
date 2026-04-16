import joblib
import pandas as pd
from app.stage2.data_prep.clean_data import clean_dataset
from app.stage2.data_prep.stratified_split import create_stratified_split
from app.stage2.evaluation.metrics import evaluate
from app.stage2.evaluation.confusion import confusion

def run():
    df = clean_dataset("stage2/datasets/cdsco_sae_train.csv")

    X_train, X_test, y_train, y_test = create_stratified_split(
        df, target_col="final_severity"
    )

    model = joblib.load("stage2/models/severity_model.pkl")
    vectorizer = joblib.load("stage2/models/vectorizer.pkl")

    X_test_vec = vectorizer.transform(X_test["narrative"])
    y_pred = model.predict(X_test_vec)

    metrics = evaluate(y_test, y_pred)
    conf = confusion(y_test, y_pred)

    return {
        "metrics": metrics,
        "confusion_matrix": conf
    }

if __name__ == "__main__":
    print(run())