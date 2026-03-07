from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_predict():

    payload = {
        "IEG": 5,
        "IDA": 6,
        "IPS": 7,
        "IAA": 8
    }

    response = client.post("/predict", json=payload)

    assert response.status_code in [200, 422]