from pathlib import Path
import joblib
import numpy as np

class StaticPredictor:
    def __init__(self, model_path: Path):
        self.artifact = None
        if model_path.is_file():
            try:
                candidate = joblib.load(model_path)
                if isinstance(candidate, dict) and {"model","feature_count"} <= set(candidate):
                    self.artifact = candidate
            except (OSError, ValueError, EOFError):
                self.artifact = None

    @property
    def ready(self):
        return self.artifact is not None

    def predict(self, landmarks):
        values = np.asarray(landmarks, dtype=np.float32)
        expected = int(self.artifact["feature_count"])
        if values.ndim != 1 or values.size != expected:
            raise ValueError("Expected %s landmark features; received %s." % (expected, values.size))
        if not np.isfinite(values).all():
            raise ValueError("Landmark features must be finite numbers.")
        model = self.artifact["model"]
        label = str(model.predict(values.reshape(1, -1))[0])
        confidence = None
        if hasattr(model, "predict_proba"):
            confidence = float(np.max(model.predict_proba(values.reshape(1, -1))[0]))
        threshold = float(self.artifact.get("confidence_threshold", 0.65))
        return {"label":label, "confidence":confidence,
                "is_uncertain":confidence is None or confidence < threshold,
                "model_version":self.artifact.get("model_version","unknown"),
                "disclaimer":"A model prediction is not proof of correct ISL form or meaning."}
