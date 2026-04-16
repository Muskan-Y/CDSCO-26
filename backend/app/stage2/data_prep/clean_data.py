import pandas as pd

# Columns that NEVER help ML & hurt generalisation
DROP_COLUMNS = [
    "remarks",
    "free_text",
    "uploaded_by",
    "timestamp"
]

def clean_dataset(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path)

    # Drop unnecessary columns if present
    df = df.drop(columns=[c for c in DROP_COLUMNS if c in df.columns])

    # Remove fully empty rows
    df = df.dropna(how="all")

    # Strip whitespace from text columns
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    return df