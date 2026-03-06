from fastapi import APIRouter
from datetime import datetime
from app.model.schema import StudentInput
from src.predict import predict
import joblib
from pathlib import Path

router = APIRouter()

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "model.pkl"
pipeline = joblib.load(MODEL_PATH)


@router.get("/")
def root():
    return {
        "message": "Passos Mágicos Risk API 🚀",
        "status": "online"
    }


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow(),
        "model_loaded": True
    }


@router.get("/model-info")
def model_info():
    return {
        "model_type": str(type(pipeline.named_steps["classifier"])),
        "n_estimators": pipeline.named_steps["classifier"].n_estimators,
        "features_count": len(
            pipeline.named_steps["preprocessor"]
            .transformers_[0][2] +
            pipeline.named_steps["preprocessor"]
            .transformers_[1][2]
        )
    }


@router.post("/predict")
def predict_endpoint(student: StudentInput):

    data = {
        "Ano nasc": student.Ano_nasc,
        "Idade 22": student.Idade_22,
        "Ano ingresso": student.Ano_ingresso,
        "INDE 22": student.INDE_22,
        "Cg": student.Cg,
        "Cf": student.Cf,
        "Ct": student.Ct,
        "Nº Av": student.Nº_Av,
        "IAA": student.IAA,
        "IEG": student.IEG,
        "IPS": student.IPS,
        "IDA": student.IDA,
        "Matem": student.Matem,
        "Portug": student.Portug,
        "Inglês": student.Inglês,
        "IPV": student.IPV,
        "IAN": student.IAN,
        "Defas": student.Defas,
        "RA": student.RA,
        "Fase": student.Fase,
        "Turma": student.Turma,
        "Nome": student.Nome,
        "Gênero": student.Gênero,
        "Instituição de ensino": student.Instituição_de_ensino,
        "Pedra 20": student.Pedra_20,
        "Pedra 21": student.Pedra_21,
        "Pedra 22": student.Pedra_22,
        "Avaliador1": student.Avaliador1,
        "Rec Av1": student.Rec_Av1,
        "Avaliador2": student.Avaliador2,
        "Rec Av2": student.Rec_Av2,
        "Avaliador3": student.Avaliador3,
        "Rec Av3": student.Rec_Av3,
        "Avaliador4": student.Avaliador4,
        "Rec Av4": student.Rec_Av4,
        "Rec Psicologia": student.Rec_Psicologia,
        "Indicado": student.Indicado,
        "Atingiu PV": student.Atingiu_PV,
        "Fase ideal": student.Fase_ideal,
        "Destaque IEG": student.Destaque_IEG,
        "Destaque IDA": student.Destaque_IDA,
        "Destaque IPV": student.Destaque_IPV,
    }

    result = predict(data)

    return result