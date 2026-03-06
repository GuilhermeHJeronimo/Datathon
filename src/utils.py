import pandas as pd
from pathlib import Path


def load_dataset(file_path: Path):
    """
    Carrega o dataset completo com todas as abas necessárias.
    """

    print("Carregando dataset...")

    df_2022 = pd.read_excel(file_path, sheet_name="PEDE2022")
    df_2023 = pd.read_excel(file_path, sheet_name="PEDE2023")
    df_2024 = pd.read_excel(file_path, sheet_name="PEDE2024")

    df_2022["ano"] = 2022
    df_2023["ano"] = 2023
    df_2024["ano"] = 2024

    df = pd.concat([df_2022, df_2023, df_2024], ignore_index=True)

    return df


def _criar_variavel_risco(df, ano):
    """
    Cria variável de risco baseada no INDE.
    """

    col_inde = f"INDE {ano}"

    if col_inde not in df.columns:
        raise ValueError(f"Coluna '{col_inde}' não encontrada no dataset.")

    def classificar(valor):

        if pd.isna(valor):
            return None

        if valor < 5:
            return "alto"
        elif valor < 7:
            return "medio"
        else:
            return "baixo"

    df["risco"] = df[col_inde].apply(classificar)

    return df


def prepare_datasets(file_path: Path):
    """
    Prepara datasets de treino e teste.
    """

    print("Preparando datasets...")

    print("Lendo abas: PEDE2022, PEDE2023, PEDE2024")

    df_2022 = pd.read_excel(file_path, sheet_name="PEDE2022")
    df_2023 = pd.read_excel(file_path, sheet_name="PEDE2023")
    df_2024 = pd.read_excel(file_path, sheet_name="PEDE2024")

    df_2022 = _criar_variavel_risco(df_2022, 22)
    df_2023 = _criar_variavel_risco(df_2023, 23)
    df_2024 = _criar_variavel_risco(df_2024, 24)

    df_train = pd.concat([df_2022, df_2023], ignore_index=True)
    df_test = df_2024.copy()

    return df_train, df_test