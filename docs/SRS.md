# Software Requirements Specification (SRS)

## 1. Purpose
SIGNBRIDGE is an academic prototype exploring computer-vision-based recognition of selected Indian Sign Language (ISL) gestures and accessible text output.

## 2. Scope
The minimum viable scope is webcam capture, hand landmark extraction, static alphabet classification, confidence-aware output and text formation. Speech output and a small set of isolated dynamic signs are planned extensions, subject to data quality and schedule. This system is not a full continuous ISL translator.

## 3. Intended users
- ISL learners practising a supported set of signs.
- People exploring basic communication support.
- Project evaluators and researchers reviewing the prototype.

## 4. Functional requirements
- FR-01: The user can start and stop webcam capture with permission.
- FR-02: The system detects a hand and extracts landmarks.
- FR-03: The classifier returns a supported label and confidence or an uncertain result.
- FR-04: The interface displays predictions and allows the user to correct/remove text.
- FR-05: The user can clear or copy the composed text.
- FR-06: Text-to-speech may read composed text when supported.
- FR-07: Learning assistant provides curated explanations and practice for supported signs.
- FR-08: The system records only data necessary for an explicitly enabled feature.

## 5. Non-functional requirements
- NFR-01: Predictions should be responsive; latency will be measured and reported.
- NFR-02: The interface should work on common modern desktop browsers.
- NFR-03: Camera use must be permission-based and clearly indicated.
- NFR-04: Uncertain and unsupported gestures must not be presented as reliable translations.
- NFR-05: Dataset provenance, consent and licensing must be documented.
- NFR-06: Code should be modular, testable and documented.

## 6. Constraints and assumptions
- Initial recognition is limited to labels represented in the validated dataset.
- Lighting, camera quality, signing variation and signer diversity affect performance.
- ISL grammar includes facial, body and spatial components beyond handshape.
- Model and framework versions will be pinned after compatibility testing.

## 7. Acceptance criteria
- A repeatable webcam-to-prediction path works for the supported static classes.
- Evaluation includes a confusion matrix and per-class precision, recall and F1.
- Testing includes signers or recordings excluded from training where feasible.
- The application communicates uncertainty and known limitations.
- Setup and demonstration instructions are reproducible.

## 8. Out of scope for the initial release
- General-purpose continuous ISL translation.
- Claims of replacing interpreters.
- Broad vocabulary coverage without validated data.
- Medical, legal or emergency communication guarantees.
