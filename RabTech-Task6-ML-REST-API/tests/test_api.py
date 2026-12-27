from fastapi.testclient import TestClient
from app.main import app, FEATURE_NAMES

client = TestClient(app)


def valid_payload():
    # A valid-shaped example; values are numeric and all required keys exist.
    return {"features": {name: 1.0 for name in FEATURE_NAMES}}


def test_root_and_health():
    assert client.get("/").status_code == 200
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["model_loaded"] is True


def test_features_endpoint():
    response = client.get("/features")
    assert response.status_code == 200
    assert response.json()["count"] == len(FEATURE_NAMES)


def test_predict_valid_payload():
    response = client.post("/predict", json=valid_payload())
    assert response.status_code == 200
    body = response.json()
    assert body["prediction"] in (0, 1)
    assert body["predicted_class"] in ("benign", "malignant")
    assert set(body["probabilities"]) == {"benign", "malignant"}
    assert abs(sum(body["probabilities"].values()) - 1.0) < 1e-6


def test_predict_missing_feature_returns_422():
    response = client.post("/predict", json={"features": {"radius_mean": 10.0}})
    assert response.status_code == 422


def test_predict_rejects_extra_field():
    payload = valid_payload()
    payload["features"]["unexpected_feature"] = 3.0
    response = client.post("/predict", json=payload)
    assert response.status_code == 422
