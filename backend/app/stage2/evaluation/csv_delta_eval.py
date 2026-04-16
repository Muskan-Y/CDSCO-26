def compare_rows(old_df, new_df):
    deltas = []
    for i in range(max(len(old_df), len(new_df))):
        old = old_df.iloc[i].to_dict() if i < len(old_df) else {}
        new = new_df.iloc[i].to_dict() if i < len(new_df) else {}
        if old != new:
            deltas.append({
                "row": i+1,
                "old": old,
                "new": new
            })
    return deltas