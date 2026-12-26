# Project Architecture

## High-level flow

```text
Webcam
  -> browser camera capture
  -> frame handling
  -> FastAPI inference endpoint (or local inference, decision pending)
  -> MediaPipe hand landmarks
  -> feature normalization
  -> trained static classifier
  -> confidence / uncertainty handling
  -> supported label
  -> text composer
  -> optional text-to-speech
```

## Components

### Frontend
React + TypeScript interface for camera controls, prediction display, text composition, correction and learning practice.

### Backend
FastAPI service for health checks, inference orchestration and model loading. Avoid transmitting or storing camera frames unless a documented feature requires it.

### ML pipeline
Dataset validation, preprocessing, landmark extraction, feature normalization, model training, evaluation and versioned model artifacts. MediaPipe is used for landmark extraction, not as the project's trained classifier.

### Learning assistant
A curated ISL learning module with sign explanations, practice prompts and feedback. It should distinguish verified learning content from generated guidance and should not invent sign definitions.

### Persistence
Supabase PostgreSQL is optional for user progress or feedback if those features are implemented. Keep camera frames out of persistent storage by default.

## Proposed API contract

- `GET /health`: service status.
- `POST /predict/static`: accepts an image/frame payload and returns label, confidence and model version.
- `GET /signs`: lists supported labels and curated metadata.
- `POST /feedback`: accepts user feedback only with clear consent and minimal fields.

Example prediction response (illustrative, not implemented):
```json
{
  "label": "A",
  "confidence": 0.91,
  "is_uncertain": false,
  "model_version": "baseline-0.1"
}
```

## Key design decisions to validate
- Browser-side versus server-side landmark extraction.
- Whether inference runs on every frame or sampled frames.
- Confidence threshold calibrated on validation data.
- Whether persistence is needed for the first release.
