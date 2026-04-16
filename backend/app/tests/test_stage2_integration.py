from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_stage2_live_sae_route():
    payload = {
        "feature": "sae",
        "content": "The patient experienced a serious adverse event with fever and hospitalization."
    }

    response = client.post("/stage2/live", json=payload)
    assert response.status_code == 200

    body = response.json()
    assert body["feature"] == "sae"
    assert "stage2_live" in body
    metrics = body["stage2_live"]
    assert "confidence" in metrics
    assert isinstance(metrics["confidence"], float)
    assert "model_metrics" in metrics
    assert set(metrics["model_metrics"].keys()) == {
        "accuracy_pct",
        "precision_pct",
        "recall_pct",
        "f1_pct"
    }


def test_process_csv_sae_includes_stage2_live():
    csv_data = "case_text\nPatient had an SAE with severe rash and required treatment.\n"
    files = {"file": ("input.csv", csv_data, "text/csv")}

    response = client.post("/process/csv?feature=sae", files=files)
    assert response.status_code == 200

    body = response.json()
    assert "rows" in body
    assert isinstance(body["rows"], list)
    assert "duplicates" in body
    assert "stage2_live" in body
    assert isinstance(body["stage2_live"], dict)
    assert body["stage2_live"]["confidence"] >= 0.0
