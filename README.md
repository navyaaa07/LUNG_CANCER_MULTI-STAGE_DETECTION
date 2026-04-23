# 🫁 Lung Scan Using Blockchain

A production-grade medical imaging platform for AI-powered lung cancer stage detection.

---

## Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 18 + Vite + Framer Motion |
| Backend | FastAPI + SQLAlchemy (async) |
| Database | PostgreSQL |
| Storage | S3-compatible (MinIO for local dev) |
| PDF | ReportLab |
| Auth | JWT (python-jose) + RBAC scaffold |

---

## Quick Start

### Prerequisites
- Node.js 18+
- Python 3.11+
- PostgreSQL 15+
- (Optional) MinIO for S3 storage

### 1. Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your DB credentials

# Run database schema
psql -U your_user -d lungscan -f db/schema.sql

# Start server
uvicorn app.main:app --reload --port 8000
```

API docs available at: http://localhost:8000/api/docs

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at: http://localhost:5173

---

## API Contracts

### POST /api/upload
Upload a scan + patient data. Returns full analysis report.

**Request:** `multipart/form-data`
- `file`: Image (JPEG/PNG/DICOM)
- `patient_data`: JSON string of patient form

**Response:**
```json
{
  "success": true,
  "scan_id": "uuid",
  "patient_id": "uuid",
  "report": { "stage": "STAGE II", "risk_level": "Moderate Risk", ... }
}
```

### POST /api/validate
Validate file only (no storage). Returns validation result.

### POST /api/infer
Run inference on an existing scan_id.

### GET /api/report/{id}
Fetch a report by ID.

### GET /api/report/{id}/pdf
Download report as PDF.

### GET /api/history
List all analyses. Supports `?search=`, `?risk=`, `?stage=`.

### DELETE /api/history/{id}
Soft-delete an analysis.

### DELETE /api/history
Soft-delete all analyses.

---

## Error Response Format

All errors follow this structure:
```json
{
  "error": {
    "code": "VALIDATION_CODE",
    "what": "What happened",
    "why": "Why it happened",
    "action": "What the user should do",
    "retry": true
  }
}
```

---

## Inference Pipeline

The 7-stage simulated pipeline in `backend/app/services/inference.py` is designed to be replaced with a real PyTorch model. The API contracts remain unchanged — simply replace `_run_model()` with your inference call.

**Stages:**
1. Preprocessing
2. Segmentation
3. Detection
4. Classification
5. Malignancy Probability Scoring
6. Confidence Scoring
7. Risk Tier Mapping

---

## Design System

- **Theme:** Strict Black & White monochrome
- **Modes:** Dark (default) + Light
- **Stage Labels:** `#FF2D2D` (bright red, bold, uppercase)
- **Risk Labels:** Neutral grayscale
- **Typography:** Space Mono (display) + DM Sans (body)
- **Animations:** Framer Motion (GPU transforms)

---

## Project Structure

```
lung-scan/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app entry
│   │   ├── core/                # Config, DB, Security
│   │   ├── api/routes/          # 5 API endpoints
│   │   ├── middleware/          # Error handling, Audit
│   │   ├── models/              # SQLAlchemy models
│   │   └── services/            # Inference, Validation, PDF
│   ├── db/schema.sql            # PostgreSQL schema
│   └── requirements.txt
└── frontend/
    ├── src/
    │   ├── pages/               # Home, Upload, Report
    │   ├── components/          # Logo, ThemeToggle, DeleteModal
    │   ├── features/            # Upload, Form, Report, History
    │   ├── hooks/               # useTheme
    │   ├── store/               # Zustand (analysisStore)
    │   ├── styles/              # CSS variables + global
    │   └── utils/               # API client
    └── package.json
```

---

## Production Notes

- Replace `SECRET_KEY` in `.env` before deploying
- Configure proper CORS origins in `app/main.py`
- Enable HTTPS / TLS termination at the load balancer
- Set up proper S3 bucket policies for scan storage
- All patient data is PHI — ensure HIPAA-compliant infrastructure
