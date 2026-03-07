import pandas as pd


def load_excel_sheet(file_path: str, sheet_name: str) -> pd.DataFrame:
    """
    Carrega uma planilha específica de um arquivo Excel.
    """
    df = pd.read_excel(file_path, sheet_name=sheet_name)
    return df


def unify_target_column(df: pd.DataFrame) -> pd.DataFrame:
    """
    Unifica a coluna de defasagem para um único nome padrão.
    """
    if "Defas" in df.columns:
        df["target_defasagem"] = df["Defas"]
    elif "Defasagem" in df.columns:
        df["target_defasagem"] = df["Defasagem"]
    else:
        raise ValueError("Coluna de defasagem não encontrada.")

    return df


def create_binary_target(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cria target binário:
    1 = aluno em risco (defasagem < 0)
    0 = aluno sem risco (defasagem == 0)
    """
    df["target_risco"] = df["target_defasagem"].apply(
        lambda x: 1 if x < 0 else 0
    )

    return df


def remove_leakage_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove colunas que causam vazamento de dados ou não devem ir ao modelo.
    """
    cols_to_remove = [
        "Defas",
        "Defasagem",
        "target_defasagem",
        "Fase Ideal",
        "Fase ideal",
        "Destaque IEG",
        "Destaque IDA",
        "Destaque IPV",
        "Nome",
        "Nome Anonimizado",
        "RA",
        "Data de Nasc"
    ]

    df = df.drop(columns=[c for c in cols_to_remove if c in df.columns], errors="ignore")

    return df


def add_year_column(df: pd.DataFrame, year: int) -> pd.DataFrame:
    """
    Adiciona coluna de ano para controle temporal.
    """
    df["year"] = year
    return 

def preprocess_data(df, year=2024):
    """
    Pipeline simples de pré-processamento para testes.
    """

    # Garantir cópia do dataframe
    df = df.copy()

    if "Defas" in df.columns:
        df["target_defasagem"] = df["Defas"]
    elif "Defasagem" in df.columns:
        df["target_defasagem"] = df["Defasagem"]
    else:
        raise ValueError("Coluna de defasagem não encontrada.")

    df["target_risco"] = df["target_defasagem"].apply(lambda x: 1 if x < 0 else 0)

    cols_to_remove = [
        "Defas",
        "Defasagem",
        "target_defasagem",
        "Fase Ideal",
        "Fase ideal",
        "Destaque IEG",
        "Destaque IDA",
        "Destaque IPV",
        "Nome",
        "Nome Anonimizado",
        "RA",
        "Data de Nasc"
    ]

    df = df.drop(columns=[c for c in cols_to_remove if c in df.columns], errors="ignore")

    df["year"] = year

    return df