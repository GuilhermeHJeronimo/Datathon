import pandas as pd
from src.model_loader import build_input


def simulate_improvement(sample, pipeline):

    improved = sample.copy()

    # melhorar indicadores
    improved["IEG"] = min(improved["IEG"] + 1.0, 10)
    improved["IDA"] = min(improved["IDA"] + 1.0, 10)
    improved["IPS"] = min(improved["IPS"] + 1.0, 10)
    improved["IAA"] = min(improved["IAA"] + 1.0, 10)

    # montar dataframe correto
    df = build_input(improved)

    pred = pipeline.predict(df)[0]

    probs = pipeline.predict_proba(df)[0]

    classes = pipeline.classes_

    result = {
        "IEG": improved["IEG"],
        "IDA": improved["IDA"],
        "IPS": improved["IPS"],
        "IAA": improved["IAA"],
        "prediction": pred,
        "probabilities": dict(zip(classes, probs))
    }

    return result