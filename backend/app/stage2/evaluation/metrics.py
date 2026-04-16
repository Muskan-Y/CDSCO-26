from sklearn.metrics import f1_score, matthews_corrcoef

def evaluate(y_true, y_pred):
    return {
        "Macro_F1": f1_score(y_true, y_pred, average="macro"),
        "MCC": matthews_corrcoef(y_true, y_pred)
    }