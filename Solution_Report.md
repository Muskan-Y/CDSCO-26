# CDSCO AI Regulatory Intelligence Platform — Solution Report

## Executive Summary

This report documents the CDSCO AI regulatory intelligence solution, covering core functionality, system architecture, model behavior, evaluation, limitations, and future enhancement plans.

## 1. Solution Overview

The platform supports regulatory workflows across three major content sources:
- Clinical application data and checklists (SUGAM)
- Serious Adverse Event (SAE) narratives
- Meeting transcripts and notes

It delivers:
- Anonymisation of sensitive PII/PHI
- Checklist completeness detection
- SAE severity classification and triage
- Meeting decision and action extraction
- Duplicate case detection
- Configurable stage metrics and report export

## 2. Key Functionality and Features

### 2.1 Anonymisation

The anonymisation pipeline covers:
- Regular expressions for Aadhaar, phone numbers, and dates
- NLP entity detection for person, organization, and location names
- Pseudonymisation and redaction to preserve privacy

### 2.2 SAE Summarisation and Severity

The SAE workflow:
- Processes raw free-text narratives
- Identifies fatal, serious, and non-serious event indicators
- Produces structured outputs for outcome, severity, and regulatory priority

### 2.3 SUGAM Checklist Validation

The SUGAM workflow:
- Supports structured CSV checklist rows and free-text application narratives
- Detects presence and absence of required application items
- Computes completion percentage and missing item lists

### 2.4 Meeting Summaries

The meeting workflow:
- Detects whether text reflects meeting minutes or discussion transcript
- Extracts decision statements and action items
- Produces concise reviewer-ready outputs

### 2.5 Duplicate Detection

Duplicates are detected using text fingerprinting:
- Normalized narrative text is hashed with SHA-256
- Exact duplicate pairs are returned for review

### 2.6 Stage-2 Metrics and Reporting

Stage-2 live metrics are generated for each workflow, delivering:
- Model decision and confidence
- Explanation text
- Latency-based ranking
- Bar chart data for front-end reporting

## 3. Detection and Verification Methodology

### 3.1 Named Entity and Pattern Detection

The solution uses a hybrid architecture:
- spaCy NER (`en_core_web_sm`) for PERSON, ORG, and GPE entity detection
- Regular expressions for structured PII tokens, including Aadhaar and phone numbers
- Domain-specific trigger lists for severity and checklist extraction

### 3.2 Extractive NLP Approach

The platform primarily uses extractive NLP and rule-based methods rather than abstractive generation. This ensures:
- predictable output
- explainable decisions
- transparent compliance checks

### 3.3 Completeness and Consistency Logic

Completeness is verified through explicit item-level rules:
- SUGAM checklist fields are marked present only when recognizable indicators exist
- Missing or unconfirmed items are flagged for review
- Consistency is validated against required application elements in structured and free-text input

### 3.4 Document Change Detection

The platform supports semantic and content-aware comparisons by:
- converting structured rows into normalized text
- comparing key checklist fields and narrative indicators
- using duplicate detection to identify repeated or unchanged inputs

## 4. Anonymisation Report

### 4.1 Sample Input and Output

**Raw input:**
`Patient John Doe Aadhaar 1234-5678-9123 phone 9876543210 admitted on 01-Jan-2025.`

**Anonymised output:**
`Patient [REDACTED] Aadhaar [PSEUDO] phone [PSEUDO] admitted on [REDACTED].`

### 4.2 Two-Step Privacy Process

1. **De-identification / pseudonymisation**
   - Tokenized identifiers are replaced with secure pseudo-values
   - Sensitive numeric identifiers are masked
2. **Irreversible anonymisation / generalisation**
   - Names, organizations, and locations are replaced with `[REDACTED]`
   - Dates are generalized or removed

### 4.3 Privacy Guarantees

The current pipeline is designed to remove direct identifiers while leaving non-sensitive structure intact for review and analytics.

## 5. Flagging Mechanism

### 5.1 Missing and Inconsistent Field Detection

The solution flags missing or inconsistent fields by:
- comparing required checklist items against present text
- marking fields as incomplete if no affirmative indicator is detected
- producing explicit `missing_items` lists for reviewer action

### 5.2 Duplicate Case Detection

Duplicate detection is performed by:
- generating text fingerprints via SHA-256 of normalized narrative text
- identifying exact duplicate pairs
- returning duplicate counts and pair indices

## 6. Classification Criteria

SAE events are classified according to textual severity markers:
- `Fatal`: death, expired, fatal, deceased
- `Serious`: hospital, ICU, ventilation, shock, sepsis, organ failure, life-threatening
- `Non-serious`: recovered, stable, discharged, resolved
- Default fallback: `Non-serious`

## 7. Source Material Strategy

### 7.1 Application Data / Checklists

The system handles both:
- structured checklist rows from CSV uploads
- free-text application narratives

It generates completion scores and identifies missing regulatory items.

### 7.2 SAE Case Narration

The SAE pipeline accepts raw narrative text and:
- extracts severity-related triggers
- generates outcome and review priority
- supports stage-2 model metrics and duplicate insights

### 7.3 Meeting Transcripts

Meeting text is normalized and scanned for:
- decisions and decision indicators
- action items and task assignments
- follow-up instructions and next steps

## 8. Standardised Output Format

Each source type is normalized into a consistent structure:
- SAE: `event_summary`, `severity`, `outcome`, `regulatory_priority`
- SUGAM: `completion_percentage`, `present_items`, `missing_items`, `status`
- Meeting: `decisions`, `action_items`, `status`

This enables rapid officer review, prioritised triage, and clear compliance reporting.

## 9. Model Evaluation

### 9.1 Performance Metrics

The evaluation pipeline measures:
- Macro F1 score
- Matthews correlation coefficient (MCC)

### 9.2 Current Validation Approach

Validation is performed using:
- a stratified train/test split of SAE data
- model artifacts loaded from trained logistic regression output
- performance reporting via offline evaluation scripts

### 9.3 Limitations

Current limitations include:
- baseline logistic regression model with TF-IDF features
- rule-based checklist parsing that may miss highly unstructured language
- exact duplicate detection that does not capture paraphrased cases
- NER redaction limited by spaCy’s base model coverage

## 10. Implementation and Scaling Plan

### 10.1 Suggested Improvements

- adopt transformer-based NLP for deeper semantic extraction
- add hyperparameter tuning and cross-validation for model robustness
- extend datasets with real-world labelled SAE narratives and checklist examples
- implement feedback loops and active learning

### 10.2 Data Security and Retrieval Enhancements

Future phases should include:
- encrypted storage for source documents and reports
- access controls and audit logging
- secure token vaults for pseudonymisation keys
- retrieval services with role-based authorization

## 11. Conclusion

This solution delivers a practical regulatory intelligence platform for CDSCO-style workflows, combining anonymisation, severity triage, checklist validation, and meeting summarisation with a focus on explainability, compliance, and reviewer usability.
