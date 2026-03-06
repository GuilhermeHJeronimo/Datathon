import os
import joblib
import pandas as pd

from pathlib import Path
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

from src.utils import prepare_datasets


def train():

    print(">>> INICIANDO TREINAMENTO <<<")
    print("Preparando datasets...")

    base_path = Path("data")

    df_train, df_test = prepare_datasets(base_path)

    target = "risco"

    if target not in df_train.columns:
        raise ValueError(f"Coluna '{target}' não encontrada.")

    # Remover linhas sem target
    df_train = df_train.dropna(subset=[target])
    df_test = df_test.dropna(subset=[target])

    # Separar X e y
    X_train = df_train.drop(columns=[target])
    y_train = df_train[target]

    X_test = df_test.drop(columns=[target])
    y_test = df_test[target]

    # Garantir mesmas colunas
    X_test = X_test.reindex(columns=X_train.columns, fill_value=None)

    # Remover colunas totalmente vazias
    X_train = X_train.dropna(axis=1, how="all")
    X_test = X_test[X_train.columns]

    # Identificar tipos
    numeric_features = X_train.select_dtypes(include=["int64", "float64"]).columns.tolist()
    categorical_features = X_train.select_dtypes(include=["object"]).columns.tolist()

    print(f"Numéricas: {len(numeric_features)}")
    print(f"Categóricas: {len(categorical_features)}")

    # 🔥 FORÇAR categóricas para string
    for col in categorical_features:
        X_train[col] = X_train[col].astype(str)
        X_test[col] = X_test[col].astype(str)

    # Pipelines
    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median"))
        ]
    )

    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore"))
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_pipeline, numeric_features),
            ("cat", categorical_pipeline, categorical_features),
        ]
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("classifier", RandomForestClassifier(
                n_estimators=200,
                random_state=42,
                class_weight="balanced"
            ))
        ]
    )

    print("\nTreinando modelo...")
    pipeline.fit(X_train, y_train)

    print("\nRealizando predições...")
    preds = pipeline.predict(X_test)

    print("\n=== MÉTRICAS ===")
    print("Accuracy:", accuracy_score(y_test, preds))

    print("\nClassification Report:")
    print(classification_report(y_test, preds, zero_division=0))

    # Salvar modelo
    models_path = Path("models")
    models_path.mkdir(exist_ok=True)

    model_file = models_path / "model.pkl"
    joblib.dump(pipeline, model_file)

    print(f"\nModelo salvo em: {model_file}")
    print("\n>>> TREINAMENTO FINALIZADO <<<")


if __name__ == "__main__":
    train()