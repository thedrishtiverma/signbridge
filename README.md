# SIGNBRIDGE

**Turning signs into conversations.**

SIGNBRIDGE is a student-built Indian Sign Language (ISL) recognition and communication project. The initial system focuses on webcam-based recognition of static ISL alphabet gestures, with a carefully selected set of dynamic signs as a stretch goal. Recognized outputs are presented as text and, where implemented, speech.

> **Scope note:** Alphabet and isolated-sign recognition are not full ISL translation. ISL is a complete language with grammar, facial expressions, body movement, spatial structure and context. The project will state its actual supported vocabulary and measured limitations.

## Academic project

**Title:** SIGNBRIDGE: Real-Time Indian Sign Language Recognition and Communication System Using Computer Vision and Machine Learning

**Status:** Proposed / in development. Planned components in this README are not claims of completed implementation.

## Objectives

- Build a real-time webcam pipeline for hand detection and landmark extraction.
- Train and evaluate machine-learning models for static ISL gesture classification.
- Explore temporal models for a limited set of dynamic signs if time and data permit.
- Convert recognized signs into editable text and optional text-to-speech.
- Provide an ISL learning assistant for explanations and guided practice.
- Evaluate accuracy, latency and robustness across signers and recording conditions.

## Proposed technology

| Layer | Tools |
|---|---|
| Frontend | React, TypeScript, Tailwind CSS |
| API | Python, FastAPI |
| Computer vision | MediaPipe, OpenCV |
| Static ML candidates | Random Forest, SVM, MLP |
| Dynamic ML candidate | LSTM / sequence model |
| Database | Supabase PostgreSQL (if required) |
| Delivery | Responsive web app / PWA |

Models listed here are candidates. The final report will identify which were actually implemented and compare them using measured results.

## Repository layout

```text
backend/                 API and inference service
frontend/                Web application
ml/
  preprocessing/         Data cleaning and feature preparation
  feature_extraction/    Landmark extraction
  static_recognition/    Static gesture classifiers
  dynamic_recognition/   Sequence experiments
  evaluation/            Metrics, plots and evaluation scripts
learning_agent/          ISL learning assistant
datasets/
  static/                Dataset instructions; raw data is not committed
  dynamic/               Dataset instructions; raw data is not committed
docs/                    SRS, architecture and project documentation
tests/                   Automated tests
project_logs/            Weekly progress and experiment records
```

## Getting started

The repository is being scaffolded. As implementation files are added, setup instructions will be expanded. For the Python environment, use Python 3.10 or 3.11 unless the selected MediaPipe release explicitly supports another version.

```bash
git clone https://github.com/thedrishtiverma/signbridge.git
cd signbridge
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
pip install -r requirements.txt
```

## Dataset integrity and responsible use

- Verify that every dataset is genuinely ISL and that labels match the signs.
- **WLASL is American Sign Language (ASL), not ISL.** It must not be presented as the project's ISL training dataset.
- Record source, license, collection method, signer consent and label mapping.
- Prefer signer-independent train/validation/test splits to reduce identity leakage.
- Do not commit private recordings, personal data, large raw datasets or credentials.
- Report per-class metrics and failure cases, not accuracy alone.

See [Dataset Documentation](docs/DATASET_DOCUMENTATION.md).

## Evaluation plan

Report accuracy, precision, recall, F1-score, confusion matrix, per-class performance, inference latency and memory use. Test different signers, lighting, backgrounds and camera positions. Avoid unsupported performance claims.

## Team workflow

Use feature branches, small descriptive commits and pull requests where practical. Keep weekly progress in `project_logs/`. All team members should contribute to testing, integration and documentation.

## Documentation

- [Software Requirements Specification](docs/SRS.md)
- [Project Architecture](docs/PROJECT_ARCHITECTURE.md)
- [Dataset Documentation](docs/DATASET_DOCUMENTATION.md)
- [Milestone Plan](docs/MILESTONE_PLAN.md)
- [Complexity and Evaluation Plan](docs/COMPLEXITY_ANALYSIS.md)

## License

No license has been selected yet. Do not assume this repository is open for reuse until a license is added.
