def consistency_check(rule_based_severity, ml_severity):
    return {
        "consistent": rule_based_severity == ml_severity,
        "rule_based": rule_based_severity,
        "ml_based": ml_severity
    }