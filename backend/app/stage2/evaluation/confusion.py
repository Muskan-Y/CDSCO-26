from sklearn.metrics import confusion_matrix

def confusion(y_true, y_pred):
    cm = confusion_matrix(y_true, y_pred)
    return {
        "TP": int(cm[1][1]),
        "TN": int(cm[0][0]),
        "FP": int(cm[0][1]),
        "FN": int(cm[1][0]),
    }
