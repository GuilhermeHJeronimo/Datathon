import joblib
import pandas as pd
from pathlib import Path


MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "model.pkl"

pipeline = joblib.load(MODEL_PATH)


def predict(data: dict):

    df = pd.DataFrame([data])

    preds = pipeline.predict(df)
    probs = pipeline.predict_proba(df)

    classes = list(pipeline.classes_)

    # Converter numpy.float64 para float padrão
    prob_dict = {
        classe: float(prob)
        for classe, prob in zip(classes, probs[0])
    }

    return {
        "classe_prevista": str(preds[0]),
        "probabilidades": prob_dict
    }


if __name__ == "__main__":

    print(">>> TESTE DE PREDIÇÃO INICIADO <<<")

    exemplo = {
        "Ano nasc": 2010,
        "Idade 22": 12,
        "Ano ingresso": 2022,
        "INDE 22": 7.5,
        "Cg": 8.0,
        "Cf": 7.0,
        "Ct": 6.5,
        "Nº Av": 4,
        "IAA": 7.8,
        "IEG": 6.9,
        "IPS": 7.1,
        "IDA": 6.2,
        "Matem": 7.0,
        "Portug": 6.5,
        "Inglês": 7.3,
        "IPV": 6.0,
        "IAN": 7.2,
        "Defas": 0,
        "RA": "123",
        "Fase": "Fase 1",
        "Turma": "A",
        "Nome": "Teste",
        "Gênero": "M",
        "Instituição de ensino": "Escola X",
        "Pedra 20": "Quartzo",
        "Pedra 21": "Quartzo",
        "Pedra 22": "Quartzo",
        "Avaliador1": "Prof1",
        "Rec Av1": "Sim",
        "Avaliador2": "Prof2",
        "Rec Av2": "Não",
        "Avaliador3": "Prof3",
        "Rec Av3": "Sim",
        "Avaliador4": "Prof4",
        "Rec Av4": "Não",
        "Rec Psicologia": "Não",
        "Indicado": "Sim",
        "Atingiu PV": "Não",
        "Fase ideal": "Sim",
        "Destaque IEG": "Não",
        "Destaque IDA": "Não",
        "Destaque IPV": "Sim"
    }

    resultado = predict(exemplo)

    print("\nResultado:")
    print(resultado)

    print("\n>>> TESTE FINALIZADO <<<")