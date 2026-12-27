# SIGNBRIDGE

**Turning signs into conversations.**

SIGNBRIDGE is an AI-powered Indian Sign Language (ISL) practice coach. The first implementation focuses on a limited, reviewed vocabulary and camera-based practice. It is not a full sentence-level ISL translator.

> **Integrity note:** The application foundation is implemented, but no verified participant dataset or trained model is currently included. Recognition remains disabled until a genuine model is trained and its feature schema is validated.

## Current implementation
- React + TypeScript + Vite web application.
- Browser camera permission flow and MediaPipe hand-landmark extraction.
- FastAPI backend with health, learning catalogue, prediction, feedback and assistant endpoints.
- Random Forest training pipeline with signer-independent holdout evaluation.
- Macro F1, accuracy, per-class report and confusion matrix generation.
- GitHub Actions workflow for backend tests and frontend build.

See [implementation status](docs/IMPLEMENTATION_STATUS.md).

## Run locally

### Backend
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app.main:app --reload
```

### Frontend
In a second terminal:
```bash
cd frontend
npm install
npm run dev
```

Open the Vite URL shown in the terminal. The frontend expects the API at `http://localhost:8000`; set `VITE_API_URL` if needed.

## Train a real model
A reviewed landmark CSV is required. See [ML pipeline instructions](ml/README.md). Do not train on synthetic features or treat ASL data as ISL.

## Scope and safety
- WLASL is ASL, not ISL.
- Do not commit raw participant recordings or consent forms.
- Keep signers separated across train/test.
- Do not present unreviewed sign content as authoritative.
- This tool is a learning aid, not a replacement for ISL educators or interpreters.

## Documentation
- [SRS](docs/SRS.md)
- [Architecture](docs/PROJECT_ARCHITECTURE.md)
- [Dataset documentation](docs/DATASET_DOCUMENTATION.md)
- [Implementation status](docs/IMPLEMENTATION_STATUS.md)
