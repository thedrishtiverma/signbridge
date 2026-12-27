# SIGNBRIDGE implementation status

Status: Stage 1 software foundation. No trained model or validated ISL dataset is claimed.

## Implemented
- FastAPI health, catalogue, static prediction, stateless feedback and bounded learning-assistant endpoints.
- Explicit MODEL_NOT_TRAINED response when no real model artifact is installed.
- Random Forest training pipeline with signer-grouped holdout evaluation.
- Accuracy, macro F1, per-class report and confusion matrix output.
- React + TypeScript + Vite application shell.
- Browser camera permission flow and MediaPipe hand-landmark extraction.
- Learning catalogue that marks sign-specific content as awaiting ISL review.
- GitHub Actions workflow for backend tests and frontend build.

## Not yet implemented
- Verified ISL-labelled dataset and trained model artifact.
- Canonical hand ordering, coordinate normalization and feature schema shared by training and browser inference.
- Dynamic-sign sequence model.
- Reviewed sign demonstrations and sign-specific feedback.
- Authentication, persistence, analytics and native mobile application.
- Deployment and end-to-end browser tests.

## Integrity gates
Never add fabricated samples or model metrics. Never use ASL data as ISL ground truth. Keep participant recordings and consent documents out of public Git. Keep all samples from one signer in one evaluation partition. Do not claim full ISL translation.
