def ingest_submission(payload):
    return {
        "anonymised": payload["data"],
        "ai_summary": payload.get("text"),
        "priority": payload.get("priority")
    }
