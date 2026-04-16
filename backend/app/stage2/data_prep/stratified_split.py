from sklearn.model_selection import train_test_split
import pandas as pd

def create_stratified_split(
    df: pd.DataFrame,
    target_col: str,
    test_size: float = 0.2,
):
    if target_col not in df.columns:
        raise ValueError(f"Target column '{target_col}' not found")

    X = df.drop(columns=[target_col])
    y = df[target_col]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        stratify=y,
        random_state=42
    )

    return X_train, X_test, y_train, y_test