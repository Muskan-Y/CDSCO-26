def check_class_distribution(labels):
    counts = labels.value_counts(normalize=True)
    return counts.to_dict()