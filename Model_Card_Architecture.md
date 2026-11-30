# CDSCO AI Regulatory Intelligence Platform — Model Card & Architecture

## 1. Model Card Overview

This document describes the AI models, privacy posture, architecture, and evaluation strategy for the CDSCO regulatory intelligence platform.

## 2. Solution Summary

The platform is designed for regulatory intelligence tasks including:
- anonymisation of sensitive clinical and application text
- SAE severity classification and summarisation
- SUGAM checklist completion evaluation
- meeting transcript summarisation and action extraction
- duplicate case detection and review prioritisation

The backend is implemented in FastAPI and the frontend in React.

## 3. Architecture

### 3.1 Backend Components

- `backend/app/main.py` — API entrypoint
- `backend/app/anonymizer` — text anonymisation and PII detection
- `backend/app/summariser` — SAE, SUGAM, and meeting summary logic
- `backend/app/compliance` — completeness and document comparison
- `backend/app/stage2` — live metrics, evaluation, and model inference
- `backend/app/utils` — CSV conversion, duplicate detection, and audit logging

### 3.2 Frontend Components

- `frontend/src/components` — UI panels for text input, file upload, results, and dashboards
- `frontend/src/utils` — PDF reporting utilities
- `frontend/src/services/api.js` — API client for backend integration

### 3.3 Data Flow

1. User submits text or uploads CSV/TXT.
2. The frontend sends content to backend endpoints.
3. The backend applies:
   - anonymisation rules and NER redaction
   - severity classification and summary heuristics
   - checklist detection
   - duplicate fingerprinting
4. Stage-2 live metrics are calculated.
5. Results returned to frontend and optionally exported to report/PDF.

## 4. Model Components

### 4.1 Anonymisation Engine

- Regular expressions detect structured PII such as Aadhaar, phone numbers, and dates.
- spaCy NER identifies PERSON, ORG, and GPE entities for contextual redaction.
- Output uses pseudonymisation plus explicit `[REDACTED]` tokens.

### 4.2 SAE Severity Classifier

- Based on scikit-learn logistic regression
- Feature extraction: TF-IDF vectorization of narrative text
- Trained on `backend/app/stage2/datasets/cdsco_sae_train.csv`
- Stored artifacts:
  - `backend/app/stage2/models/severity_model.pkl`
  - `backend/app/stage2/models/vectorizer.pkl`

### 4.3 SUGAM Checklist Parser

- Supports both structured CSV rows and free-text input
- Uses predefined checklist item keywords
- Computes completion percentage and identifies missing items

### 4.4 Meeting Summary Engine

- Uses keyword-based extraction for decisions and action items
- Normalizes punctuation and newlines for robust parsing
- Outputs structured meeting summary objects

### 4.5 Duplicate Detection

- Fingerprinting uses SHA-256 on normalized text
- Exact duplicate pairs are returned to highlight repeated cases

## 5. Dataset Provenance and Quality

### 5.1 Data Sources

Primary datasets available in repository:
- `backend/app/stage2/datasets/cdsco_sae_train.csv`
- `backend/app/stage2/datasets/sae_stage2_cases.csv`
- `backend/app/stage2/datasets/cdsco_sae_duplicates.csv`
- `backend/app/stage2/datasets/application_new.csv`
- `backend/app/stage2/datasets/application_old.csv`
- `backend/app/stage2/datasets/sugam_clinical_application.csv`
- `backend/data/structured/clinical_sae.csv`
- `backend/data/unstructured/sae_narrative.txt`

### 5.2 Data Preparation

- Cleaning removes non-informative columns and empty rows
- Text fields are stripped of whitespace
- Structured rows can be converted into normalized text for consistent processing

### 5.3 Coverage and Quality

The solution is built for regulatory workflows and covers:
- SAE case narratives
- application checklist fields
- text-based meeting records
- structured and unstructured ingestion modes

Quality is enforced with dataset cleaning and explicit field-level validation.

## 6. Evaluation Strategy

### 6.1 Model Metrics

Evaluation metrics include:
- Macro F1 score
- Matthews correlation coefficient (MCC)

### 6.2 Validation Workflow

- A stratified train/test split is created for severity data
- Model predictions are compared to test labels
- Evaluation results are exposed through stage-2 reporting utilities

## 7. Security and Privacy

### 7.1 Privacy Controls

- Sensitive identifiers are pseudonymised and redacted
- NER-based redaction is used for contextual entity masking
- Duplicate detection only uses normalized hash fingerprints

### 7.2 Data Security Recommendations

For production deployment, add:
- encrypted data storage
- role-based access control
- request and response audit logging
- secure token and key management

### 7.3 Limitations and Risk

Current privacy limitations:
- regex-based patterns may miss non-standard identifier formats
- NER redaction depends on spaCy base models
- duplicate detection is exact-text only

## 8. Deployment Notes

- The FastAPI app runs from `backend/app/main.py`
- Stage-2 routers are included from `backend/app/stage2/api`
- CORS is configured for local frontend development

## 9. Replicability and Reuse

The architecture is suitable for other sectors requiring:
- clinical and regulatory review
- anonymisation of sensitive text
- checklist completeness validation
- severity and priority triage
- meeting minutes analysis

Potential reuse sectors include healthcare compliance, pharmacovigilance, legal intake, and operational risk review.

## 10. Contact and Maintenance

This model card and architecture document is intended to support auditors, reviewers, and developers who maintain or extend the CDSCO AI regulatory intelligence solution.
