#!/usr/bin/env python3
"""Train a baseline Random Forest from reviewed landmark-feature CSV data."""
import argparse, json
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import GroupShuffleSplit

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--output", type=Path, default=Path("models/static_classifier.joblib"))
    parser.add_argument("--test-size", type=float, default=0.2)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    if not 0.1 <= args.test_size <= 0.5:
        parser.error("--test-size must be between 0.1 and 0.5")
    df = pd.read_csv(args.csv_file)
    if not {"label","signer_id"} <= set(df.columns):
        raise SystemExit("CSV must contain label and signer_id.")
    features = [c for c in df.columns if c.startswith("f") and c[1:].isdigit()]
    if not features:
        raise SystemExit("Expected numeric feature columns f0, f1, ...")
    if df[features].isna().any().any() or not np.isfinite(df[features].to_numpy(float)).all():
        raise SystemExit("Feature data contains missing or non-finite values.")
    if df[["label","signer_id"]].isna().any().any():
        raise SystemExit("label and signer_id cannot be empty.")
    if df.signer_id.nunique() < 3 or df.label.nunique() < 2:
        raise SystemExit("Need at least 3 signers and 2 labels.")
    split = GroupShuffleSplit(n_splits=1, test_size=args.test_size, random_state=args.seed)
    train_idx, test_idx = next(split.split(df[features], df.label, groups=df.signer_id))
    train, test = df.iloc[train_idx], df.iloc[test_idx]
    if set(train.signer_id) & set(test.signer_id):
        raise SystemExit("Signer leakage detected.")
    missing_test = set(train.label) - set(test.label)
    missing_train = set(test.label) - set(train.label)
    if missing_test or missing_train:
        raise SystemExit("Signer split lacks class coverage. Collect more signers per class; do not switch to random sample splitting.")
    model = RandomForestClassifier(n_estimators=300, class_weight="balanced",
                                   min_samples_leaf=2, random_state=args.seed, n_jobs=-1)
    model.fit(train[features], train.label)
    pred = model.predict(test[features])
    labels = sorted(df.label.astype(str).unique())
    metrics = {"accuracy":float(accuracy_score(test.label,pred)),
               "macro_f1":float(f1_score(test.label,pred,labels=labels,average="macro",zero_division=0)),
               "classification_report":classification_report(test.label,pred,labels=labels,output_dict=True,zero_division=0),
               "confusion_matrix":confusion_matrix(test.label,pred,labels=labels).tolist(),
               "labels":labels,"train_signers":sorted(train.signer_id.astype(str).unique()),
               "test_signers":sorted(test.signer_id.astype(str).unique()),
               "n_train":len(train),"n_test":len(test),
               "warning":"Metrics apply only to this dataset, vocabulary, split and capture conditions."}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    joblib.dump({"model":model,"labels":labels,"feature_count":len(features),
                 "feature_columns":features,"model_version":"rf-static-0.1",
                 "confidence_threshold":0.65},args.output)
    metrics_path = args.output.with_suffix(".metrics.json")
    metrics_path.write_text(json.dumps(metrics,indent=2),encoding="utf-8")
    print(json.dumps({"accuracy":metrics["accuracy"],"macro_f1":metrics["macro_f1"],
                      "model":str(args.output),"metrics":str(metrics_path),
                      "train_signers":len(metrics["train_signers"]),
                      "test_signers":len(metrics["test_signers"])},indent=2))

if __name__ == "__main__":
    main()
