import pandas as pd
from src.preprocessing import preprocess_data


def test_preprocessing():

    df = pd.DataFrame({
        "Defas": [-1],
        "IEG": [5],
        "IDA": [6]
    })

    result = preprocess_data(df)

    assert "target_risco" in result.columns