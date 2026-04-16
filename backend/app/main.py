import io

import pandas as pd
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from models.schemas import TextRequest

# ✅ Stage‑1 core logic
from app.anonymizer.anonymise import anonymise_structured_row, anonymise_text
from app.summariser.sae import summarise_sae
from app.summariser.sugam import summarise_sugam
from app.summariser.meeting import summarise_meeting

from app.compliance.completeness import check_completeness
from app.compliance.compare import compare_documents
from app.compliance.csv_compare import compare_csv

from app.stage2.api.stage2_routes import router as stage2_router, stage2_live
from app.stage2.api.evaluation_routes import router as stage2_eval_router
from app.stage2.inference.predict_severity import predict_severity_with_metrics
from app.utils.csv_to_text import row_to_text
from app.utils.audit import log_event
from app.utils.classification.duplicate import detect_duplicates

# ✅ App init
app = FastAPI(
    title="CDSCO AI Regulatory Intelligence Platform",
    version="2.0"
)

# ✅ Stage‑2 routers
app.include_router(stage2_router)
app.include_router(stage2_eval_router)

# ✅ CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def _run_stage2_live(feature: str, content: str):
    response = stage2_live({"feature": feature, "content": content})
    return response.get("stage2_live", response)


# ===============================
#        TEXT ENDPOINTS
# ===============================

@app.post("/anonymise")
def anonymise_endpoint(request: TextRequest):
    log_event("Anonymisation request")
    anonymised = anonymise_text(request.text)
    stage2 = _run_stage2_live("anonymise", request.text)
    return {"anonymised_text": anonymised, "stage2_live": stage2}

@app.post("/summarise/sae")
def sae_summary(request: TextRequest):
    summary = summarise_sae(request.text)
    stage2 = _run_stage2_live("sae", request.text)
    return {"summary": summary, "stage2_live": stage2}

@app.post("/summarise/sugam")
def sugam_summary(request: TextRequest):
    summary = summarise_sugam(request.text)
    stage2 = _run_stage2_live("sugam", request.text)
    return {"summary": summary, "stage2_live": stage2}

@app.post("/summarise/meeting")
def meeting_summary(request: TextRequest):
    summary = summarise_meeting(request.text)
    stage2 = _run_stage2_live("meeting", request.text)
    return {"summary": summary, "stage2_live": stage2}

@app.post("/compliance/completeness")
def completeness(request: TextRequest):
    result = check_completeness(request.text)
    stage2 = _run_stage2_live("completeness", request.text)
    return {"completeness": result, "stage2_live": stage2}

@app.post("/compliance/compare")
def compare(old: TextRequest, new: TextRequest):
    return compare_documents(old.text, new.text)


# ===============================
#        CSV ENDPOINTS
# ===============================

@app.post("/anonymise/csv-upload")
async def anonymise_csv_upload(file: UploadFile = File(...)):
    file_bytes = await file.read()
    file_text = file_bytes.decode("utf-8", errors="ignore")
    df = pd.read_csv(io.StringIO(file_text))
    rows = [anonymise_structured_row(row.to_dict()) for _, row in df.iterrows()]
    stage2 = _run_stage2_live("anonymise", file_text)
    return {"rows": rows, "stage2_live": stage2}


@app.post("/process/csv")
async def process_csv(feature: str, file: UploadFile = File(...)):
    file_bytes = await file.read()
    file_text = file_bytes.decode("utf-8", errors="ignore")
    df = pd.read_csv(io.StringIO(file_text))

    results = []
    row_texts = []

    for _, row in df.iterrows():
        row_dict = row.to_dict()

        if feature == "sae":
            text = row_to_text(row_dict)
            row_texts.append(text)
            rule = summarise_sae(text)
            ml = predict_severity_with_metrics(text)
            results.append({
                "case_text": text,
                "rule_severity": rule["severity"],
                "ml_severity": ml["prediction"],
                "confidence": ml["confidence"],
                "agreement": rule["severity"] == ml["prediction"]
            })

        elif feature == "sugam":
            results.append(summarise_sugam(row_dict))

        elif feature == "meeting":
            text = row_to_text(row_dict)
            results.append(summarise_meeting(text))

        elif feature == "anonymise":
            results.append(anonymise_structured_row(row_dict))

        elif feature == "completeness":
            text = row_to_text(row_dict)
            results.append(check_completeness(text))

        else:
            results.append({"error": f"Unsupported feature: {feature}"})

    stage2 = _run_stage2_live(feature, file_text)
    duplicates = detect_duplicates(row_texts) if feature == "sae" else {}

    return {"rows": results, "duplicates": duplicates, "stage2_live": stage2}


@app.post("/compliance/csv-compare")
async def csv_compare_endpoint(
    old_file: UploadFile = File(...),
    new_file: UploadFile = File(...)
):
    return compare_csv(old_file.file, new_file.file)
