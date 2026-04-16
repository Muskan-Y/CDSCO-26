def k_anonymity(df, quasi_identifiers):
    groups = df.groupby(quasi_identifiers)
    return min(len(group) for _, group in groups)

def l_diversity(df, sensitive_attr, quasi_identifiers):
    groups = df.groupby(quasi_identifiers)
    return min(
        group[sensitive_attr].nunique() for _, group in groups
    )