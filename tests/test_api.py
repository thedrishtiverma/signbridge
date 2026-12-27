from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_health_reports_scope():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert "not continuous ISL translation" in response.json()["scope"]

def test_catalogue_marks_unreviewed_content():
    response = client.get("/api/v1/signs")
    assert response.status_code == 200
    assert any(x["status"] == "awaiting-review" for x in response.json()["items"])

def test_prediction_is_unavailable_without_model():
    response = client.post("/api/v1/predict/static", json={"landmarks":[0.1,0.2,0.3]})
    assert response.status_code == 503
    assert response.json()["detail"]["code"] == "MODEL_NOT_TRAINED"

def test_assistant_disclaims_sentence_translation():
    response = client.post("/api/v1/assistant", json={"question":"Can you translate a full sentence?"})
    assert response.status_code == 200
    assert "does not translate continuous ISL" in response.json()["answer"]
