from pathlib import Path
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from backend.app.services.predictor import StaticPredictor
from backend.app.services.catalog import CATALOG, answer_question

ROOT = Path(__file__).resolve().parents[2]
MODEL_PATH = Path(os.getenv("SIGNBRIDGE_MODEL_PATH", ROOT / "models" / "static_classifier.joblib"))
predictor = StaticPredictor(MODEL_PATH)

app = FastAPI(title="SIGNBRIDGE API", version="0.1.0",
              description="Limited-vocabulary ISL practice support, not a full ISL translator.")
origins = [x.strip() for x in os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=False,
                   allow_methods=["GET", "POST"], allow_headers=["*"])

class PredictionRequest(BaseModel):
    landmarks: list[float] = Field(min_length=1, max_length=256)
    expected_label: str | None = Field(default=None, max_length=40)

class QuestionRequest(BaseModel):
    question: str = Field(min_length=2, max_length=500)

@app.get("/health")
def health():
    return {"status":"ok", "service":"signbridge-api", "model_loaded":predictor.ready,
            "scope":"limited-vocabulary practice; not continuous ISL translation"}

@app.get("/api/v1/signs")
def signs():
    return {"items":CATALOG, "count":len(CATALOG)}

@app.post("/api/v1/predict/static")
def predict_static(payload: PredictionRequest):
    if not predictor.ready:
        raise HTTPException(status_code=503, detail={"code":"MODEL_NOT_TRAINED",
          "message":"No trained model is installed. Add verified labelled ISL samples and train the baseline first."})
    try:
        result = predictor.predict(payload.landmarks)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    result["practice_outcome"] = ("matched" if payload.expected_label and result["label"] == payload.expected_label
                                  else "try_again" if payload.expected_label else "prediction_only")
    return result

@app.post("/api/v1/assistant")
def assistant(payload: QuestionRequest):
    return answer_question(payload.question)

@app.post("/api/v1/feedback")
def feedback(payload: dict):
    # Stateless by design until consent, retention and deletion controls are approved.
    return {"accepted":False, "stored":False,
            "message":"Feedback is not stored in this release. Do not submit personal information."}
