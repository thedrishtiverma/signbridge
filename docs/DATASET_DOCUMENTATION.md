# Dataset Documentation

## Dataset policy
The project requires correctly labelled **Indian Sign Language (ISL)** data. Dataset name, source URL, license, collection date, label mapping and permitted use must be recorded before training.

**Important:** WLASL is an American Sign Language (ASL) dataset. It is not an ISL training dataset and must not be relabelled or represented as ISL.

## Candidate data sources
- A verified ISL alphabet dataset, after checking its actual contents, label definitions and license.
- A custom dataset recorded by the team with informed participant consent and documented sign guidance.
- Additional institutional or research datasets only where access and reuse terms permit.

## Suggested structure
```text
datasets/
  static/
    README.md
    A/
    B/
    ...
  dynamic/
    README.md
    hello/
    thank_you/
  metadata.csv
```

Keep raw media outside Git unless its license and consent explicitly permit redistribution. Dynamic signs should preserve temporal information as video or landmark sequences, not be reduced to a single still image.

## Metadata fields
Recommended fields: sample_id, label, sign_language, signer_id (pseudonymous), source, capture_session, handedness, camera_view, lighting_note, license_or_consent_reference, split.

## Quality and leakage controls
- Validate each label with an ISL-competent reviewer where possible.
- Include multiple signers and realistic capture conditions.
- Split by signer where feasible so the same signer does not appear in both training and test sets.
- Check class balance, duplicate frames, corrupt files and inconsistent labels.
- Maintain a dataset card and record exclusions.

## Consent and privacy
Explain the purpose, recording method, storage, access, retention and intended publication before recording participants. Use pseudonymous IDs. Do not upload identifiable recordings publicly without explicit permission.

## Dataset card template
- Dataset name and version:
- ISL sign/label source:
- Source URL or collection method:
- License / consent:
- Number of signers:
- Classes and samples per class:
- Capture conditions:
- Known limitations:
- Train/validation/test split method:
- Date last reviewed:
