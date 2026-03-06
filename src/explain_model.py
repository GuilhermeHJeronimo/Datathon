import shap
import pandas as pd
import joblib
import numpy as np

MODEL_PATH = "models/model.pkl"

pipeline = joblib.load(MODEL_PATH)

model = pipeline.steps[-1][1]

explainer = shap.TreeExplainer(model)


def generate_shap_explanation(df):

    # aplicar preprocessamento
    X = pipeline[:-1].transform(df)

    # converter sparse -> dense
    if hasattr(X, "toarray"):
        X = X.toarray()

    # garantir float
    X = X.astype(float)

    shap_values = explainer.shap_values(X, check_additivity=False)

    # classificação binária retorna lista
    if isinstance(shap_values, list):
        shap_values = shap_values[0]

    # pegar primeira linha
    values = shap_values[0]

    # garantir 1D
    values = np.ravel(values)

    importance = pd.DataFrame({
        "feature": [f"Feature {i}" for i in range(len(values))],
        "impact": np.abs(values)
    })

    importance = importance.sort_values(
        "impact",
        ascending=False
    )

    return importance