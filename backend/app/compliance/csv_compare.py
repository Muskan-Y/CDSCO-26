import pandas as pd

def compare_csv(old_file, new_file):
    old_df = pd.read_csv(old_file)
    new_df = pd.read_csv(new_file)

    differences = []

    for i in range(max(len(old_df), len(new_df))):
        old_row = old_df.iloc[i].to_dict() if i < len(old_df) else {}
        new_row = new_df.iloc[i].to_dict() if i < len(new_df) else {}

        if old_row != new_row:
            differences.append({
                "row": i + 1,
                "old": old_row,
                "new": new_row
            })

    return {
        "total_changed_rows": len(differences),
        "row_differences": differences
    }