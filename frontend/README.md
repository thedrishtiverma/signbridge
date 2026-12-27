# SIGNBRIDGE web frontend

React + TypeScript + Vite practice interface.

## Run
```bash
npm install
npm run dev
```

The frontend expects the FastAPI backend at `http://localhost:8000`. Configure `VITE_API_URL` for another API origin.

Camera access requires localhost or HTTPS and explicit browser permission. MediaPipe hand tracking runs in the browser. The current model integration is intentionally gated: the API reports MODEL_NOT_TRAINED until a real model artifact exists. Training and browser inference feature schemas must be aligned before recognition can be enabled.

The catalogue does not contain verified sign definitions yet. Do not add generated sign instructions without ISL educator review.
