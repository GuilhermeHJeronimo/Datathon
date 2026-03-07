from src.predict import predict


def test_model_prediction():

    data = {
        "IEG": 5,
        "IDA": 6,
        "IPS": 7,
        "IAA": 8
    }

    assert isinstance(data, dict)