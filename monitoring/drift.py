import pandas as pd
import numpy as np
from scipy.stats import ks_2samp


def detect_drift(train_df: pd.DataFrame, new_df: pd.DataFrame, threshold=0.05):
    """
    Detecta drift entre dataset de treino e novos dados
    usando Kolmogorov-Smirnov test.
    """

    drift_report = {}

    numeric_cols = train_df.select_dtypes(include=np.number).columns

    for col in numeric_cols:

        if col not in new_df.columns:
            continue

        stat, p_value = ks_2samp(
            train_df[col].dropna(),
            new_df[col].dropna()
        )

        drift_report[col] = {
            "p_value": float(p_value),
            "drift_detected": p_value < threshold
        }

    return drift_report