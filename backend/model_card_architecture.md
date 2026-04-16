# CDSCO AI Regulatory Intelligence Platform — Model Card and Architecture

## Overview
This document summarizes the architecture, model components, and evaluation approach used by the backend AI platform.

## Core Architecture
- FastAPI backend serving Stage 1 and Stage 2 endpoints.
- React frontend consuming backend APIs and generating stage reports, CSV downloads, and PDF exports.
- Modular package structure under `backend/app` with separate domains:
  - `anonymizer` for PII/PHI detection and masking
  - `summariser` for SAE, Sugam, and meeting summarization
  - `compliance` for completeness, document compare, and CSV comparison
  - `stage2` for live metrics, evaluation, and inference workflows

## Stage 2 Live Metrics
The Stage 2 module provides live evaluation data for text and CSV inputs.
- Exposed at `/stage2/live`
- Supports features: `sae`, `sugam`, `meeting`, `csv`, `anonymise`, `completeness`
- Returns:
  - `decision`
  - `confidence`
  - `explanation`
  - `latency_ms`
  - `model_metrics`
  - `chart_data`

## Model Components
### SAE Severity Prediction
- `predict_severity_with_metrics` provides prediction and confidence score.
- Used for both text summary and CSV batch workflows.

### Summarisation Models
- `summarise_sae` for SAE case summarization.
- `summarise_sugam` for Sugam application summarisation.
- `summarise_meeting` for meeting transcript extraction.

### Completeness and Comparison
- `check_completeness` assesses regulatory completeness of text documents.
- `compare_documents` and `compare_csv` support document-level and CSV-level comparison.

## CSV and Duplicate Detection
- CSV upload and processing endpoints support batch anonymization, summarization, and compliance checks.
- Duplicate SAE narratives are detected via `app.utils.classification.duplicate.detect_duplicates`.
- Results include a `duplicates` field for cluster and duplicate insights.

## Evaluation and Reporting
- Live metrics are used to generate bar chart and heatmap visuals for frontend PDF exports.
- The architecture supports direct CSV downloads of processed results.

## Testing and Validation
- A new backend test suite targets Stage 2 route behavior and CSV integration.
- Example tests are included in `backend/app/tests/test_stage2_integration.py`.

## Deployment Notes
- The FastAPI app is defined in `backend/app/main.py` and includes Stage 2 routers from `backend/app/stage2/api`.
- CORS is configured for `http://localhost:3000` to support local frontend development.
- Production deployments should ensure model artifacts and data access comply with regulatory controls.
