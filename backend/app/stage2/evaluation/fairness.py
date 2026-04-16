def group_distribution(df, protected_attr):
    return df[protected_attr].value_counts(normalize=True).to_dict()
