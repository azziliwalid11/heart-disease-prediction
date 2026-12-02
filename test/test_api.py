import pytest
from fastapi.testclient import TestClient
from app.main import app


# Create a test client and start the application
@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test_client:
        yield test_client


# Valid fictional patient data
valid_data = {
    "male": 1,
    "age": 55,
    "education": 2,
    "currentSmoker": 1,
    "cigsPerDay": 15,
    "BPMeds": 0,
    "prevalentStroke": 0,
    "prevalentHyp": 1,
    "diabetes": 0,
    "totChol": 240,
    "sysBP": 140,
    "diaBP": 90,
    "BMI": 27.5,
    "heartRate": 75,
    "glucose": 95
}


# Test if the API is running
def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


# Test if the model is loaded
def test_ready(client):
    response = client.get("/ready")

    assert response.status_code == 200
    assert response.json()["model_loaded"] is True


# Test prediction with valid data
def test_predict_valid(client):
    response = client.post("/predict", json=valid_data)

    assert response.status_code == 200

    result = response.json()

    assert result["prediction"] in [0, 1]
    assert 0 <= result["probability"] <= 1


# Test prediction with a missing feature
def test_predict_missing_feature(client):
    data = valid_data.copy()
    del data["age"]

    response = client.post("/predict", json=data)

    assert response.status_code == 422


# Test prediction with an invalid value
def test_predict_invalid_value(client):
    data = valid_data.copy()
    data["age"] = -10

    response = client.post("/predict", json=data)

    assert response.status_code == 422


# Test prediction with an unknown feature
def test_predict_unknown_feature(client):
    data = valid_data.copy()
    data["unknown_feature"] = 100

    response = client.post("/predict", json=data)

    assert response.status_code == 422