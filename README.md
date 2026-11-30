# CDSCO AI Regulatory Intelligence Platform

A full-stack platform for anonymising CDSCO regulatory documents, processing clinical narratives, analysing compliance completeness, summarising meeting records, and prioritising adverse event reports.

## Features

- Data anonymisation for PII and PHI
- Aadhaar, phone, name, date, diagnosis, and hospital redaction
- CSV row anonymisation
- SUGAM application checklist analysis
- SAE adverse event severity classification
- Meeting decision and action-item extraction
- Clinical application completeness checks
- CSV processing and duplicate detection
- Stage-2 ML evaluation and live metrics
- Regulatory compliance dashboards
- Audit logging

## Tech Stack

### Frontend

- React
- Axios
- Chart.js
- jsPDF

### Backend

- Python
- FastAPI
- Pydantic
- Pandas
- spaCy
- scikit-learn
- Uvicorn

## Project Structure

```text
cdsco-anonymiser/
├── backend/
│   ├── app/
│   │   ├── anonymizer/
│   │   ├── compliance/
│   │   ├── stage2/
│   │   ├── summariser/
│   │   ├── utils/
│   │   └── main.py
│   ├── models/
│   ├── requirements.txt
│   └── audit.log
├── frontend/
│   ├── public/
│   ├── src/
│   └── package.json
├── LICENSE
└── README.md
```

## Prerequisites

- Python 3.10 or newer
- Node.js 18 or newer
- npm
- Git

## Installation

### 1. Clone the Repository

```powershell
git clone https://github.com/Muskan-Y/CDSCO-26.git
cd CDSCO-26
```

### 2. Create a Python Virtual Environment

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
```

For Command Prompt:

```bat
venv\Scripts\activate.bat
```

### 3. Install Backend Dependencies

```powershell
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### 4. Install Frontend Dependencies

Open another terminal:

```powershell
cd frontend
npm install
```

## Running the Application

### Start the Backend

From the backend directory:

```powershell
.\venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

The backend API will run at:

```text
http://127.0.0.1:8000
```

FastAPI documentation:

```text
http://127.0.0.1:8000/docs
```

### Start the Frontend

From the frontend directory:

```powershell
npm start
```

The frontend will run at:

```text
http://localhost:3000
```

## Available Workflows

### Text Anonymisation

Masks Aadhaar numbers, phone numbers, dates, person names, diagnoses, hospitals, and other detected entities.

### SUGAM Checklist

Checks whether required clinical trial or bioequivalence application documents are available and calculates checklist completion.

### SAE Summary

Analyses adverse event narratives and identifies:

- Fatal events
- Serious events
- Non-serious events
- Regulatory priority
- Possible outcome

### Meeting Summary

Extracts:

- Decisions
- Approvals
- Rejections
- Deferrals
- Action items
- Follow-up tasks

### Completeness Check

Checks regulatory application text for mandatory sections and reports present and missing fields.

### CSV Processing

Upload CSV files for:

- Anonymisation
- SAE severity processing
- SUGAM checklist processing
- Meeting summary processing
- Completeness checks
- Duplicate detection

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/anonymise` | Anonymise text |
| POST | `/anonymise/csv-upload` | Anonymise CSV rows |
| POST | `/summarise/sae` | Summarise an SAE narrative |
| POST | `/summarise/sugam` | Process a SUGAM application |
| POST | `/summarise/meeting` | Extract meeting decisions |
| POST | `/compliance/completeness` | Check document completeness |
| POST | `/compliance/compare` | Compare two text documents |
| POST | `/compliance/csv-compare` | Compare two CSV files |
| POST | `/process/csv` | Process CSV data by feature |
| POST | `/stage2/live` | Run live Stage-2 inference |
| GET | `/stage2/evaluation` | Retrieve model evaluation metrics |

## Testing

Run backend tests:

```powershell
cd backend
pytest
```

Run frontend tests:

```powershell
cd frontend
npm test
```

## Data Privacy

The application is intended for anonymising sensitive data, but the accuracy of anonymisation must be validated before production use.

Before processing real patient data:

- Verify detected entities manually
- Test against representative datasets
- Encrypt stored databases
- Restrict API access
- Secure audit logs
- Follow applicable healthcare and data protection regulations
- Avoid retaining unnecessary identifiable information

## Sensitive Files

The repository ignores runtime and sensitive files such as:

- `.env`
- `*.log`
- `*.db`
- `*.sqlite`
- `audit.log`
- `token_vault.db`
- `node_modules`
- Python virtual environments

## Building the Frontend

Create a production build:

```powershell
cd frontend
npm run build
```

The generated files are placed in:

```text
frontend/build
```

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

## Author

Muskan Yadav
