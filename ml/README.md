# SIGNBRIDGE ML pipeline

The baseline trainer consumes a reviewed landmark-feature CSV. It does not generate data or infer ISL labels.

Required columns: label, signer_id, and numeric feature columns f0, f1, ... . Use pseudonymous signer IDs. Preserve source, licence/consent and label-review records in the dataset repository.

Run from repository root:

    python ml/train_static.py path/to/reviewed_landmarks.csv --output models/static_classifier.joblib

The script performs signer-grouped holdout evaluation and reports accuracy, macro F1, per-class metrics and a confusion matrix. It refuses insufficient signer/class coverage rather than silently using a random sample split.

Do not use WLASL as ISL ground truth. WLASL is ASL. Do not train on synthetic features or claim fabricated metrics. Training and inference must share the same landmark ordering and normalization.
