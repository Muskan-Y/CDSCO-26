from sklearn.metrics import f1_score, matthews_corrcoef

def classification_metrics(y_true, y_pred):
    return {
        "Macro_F1": f1_score(y_true, y_pred, average="macro"),
        "MCC": matthews_corrcoef(y_true, y_pred)
    }