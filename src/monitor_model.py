import pandas as pd
from pathlib import Path
from monitoring.drift import detect_drift
from src.utils import load_dataset


print(">>> MONITORAMENTO DE DRIFT <<<")

data_path = Path("data/raw/PEDE 2024 - DATATHON.xlsx")

df = load_dataset(data_path)

train_df = df[df["Ano ingresso"] < 2024]
new_df = df[df["Ano ingresso"] == 2024]

report = detect_drift(train_df, new_df)

print("\nDrift Report:\n")

for feature, info in report.items():

    if info["drift_detected"]:
        print(f"⚠️ DRIFT DETECTADO em {feature} | p-value={info['p_value']:.4f}")