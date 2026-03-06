import joblib
import pandas as pd

MODEL_PATH = "models/model.pkl"


def load_pipeline():
    
    print(">>> CARREGANDO MODELO <<<")
    
    pipeline = joblib.load(MODEL_PATH)
    
    print("Modelo carregado com sucesso")
    
    return pipeline


def build_input(user_data):

    """
    Cria um dataframe com TODAS as features esperadas pelo modelo
    """

    columns = [
        'RA',
        'Nome',
        'Gênero',
        'Ano nasc',
        'Ano ingresso',
        'Instituição de ensino',
        'Turma',
        'Fase',
        'Fase ideal',
        'INDE 22',
        'IEG',
        'IDA',
        'IPS',
        'IPP',
        'IPV',
        'IAN',
        'IAA',
        'Defas',
        'Pedra 20',
        'Pedra 21',
        'Pedra 22',
        'Atingiu PV',
        'Destaque IEG',
        'Destaque IDA',
        'Destaque IPV',
        'Indicado',
        'Rec Av1',
        'Rec Av2',
        'Rec Av3',
        'Rec Av4',
        'Rec Psicologia',
        'Nº Av',
        'Avaliador1',
        'Avaliador2',
        'Avaliador3',
        'Avaliador4',
        'Matem',
        'Portug',
        'Inglês',
        'Cg',
        'Cf',
        'Ct',
        'Idade 22'
    ]

    data = {}

    for col in columns:
        data[col] = 0

    # preencher dados informados
    data["IEG"] = user_data["IEG"]
    data["IDA"] = user_data["IDA"]
    data["IPS"] = user_data["IPS"]
    data["IAA"] = user_data["IAA"]

    df = pd.DataFrame([data])

    return df