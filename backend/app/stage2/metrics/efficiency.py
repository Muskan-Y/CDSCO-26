def efficiency_metrics(baseline_min, ai_min, cases):
    return {
        "avg_time_saved_min": baseline_min - ai_min,
        "reduction_percent": round(
            ((baseline_min - ai_min) / baseline_min) * 100, 2
        ),
        "cases_processed": cases
    }