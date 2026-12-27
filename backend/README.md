# SIGNBRIDGE backend

FastAPI service for health, reviewed learning catalogue, static landmark inference and bounded learning guidance.

Run from repository root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app.main:app --reload
```

API documentation: http://127.0.0.1:8000/docs

The API returns HTTP 503 with `MODEL_NOT_TRAINED` until a genuine training run creates `models/static_classifier.joblib`. Do not create fabricated model artifacts. Camera frames and feedback are not persisted in this release.
