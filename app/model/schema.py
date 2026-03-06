from pydantic import BaseModel


class StudentInput(BaseModel):

    # Numéricas
    Ano_nasc: int
    Idade_22: int
    Ano_ingresso: int
    INDE_22: float
    Cg: float
    Cf: float
    Ct: float
    Nº_Av: int
    IAA: float
    IEG: float
    IPS: float
    IDA: float
    Matem: float
    Portug: float
    Inglês: float
    IPV: float
    IAN: float
    Defas: int

    # Categóricas
    RA: str
    Fase: str
    Turma: str
    Nome: str
    Gênero: str
    Instituição_de_ensino: str
    Pedra_20: str
    Pedra_21: str
    Pedra_22: str
    Avaliador1: str
    Rec_Av1: str
    Avaliador2: str
    Rec_Av2: str
    Avaliador3: str
    Rec_Av3: str
    Avaliador4: str
    Rec_Av4: str
    Rec_Psicologia: str
    Indicado: str
    Atingiu_PV: str
    Fase_ideal: str
    Destaque_IEG: str
    Destaque_IDA: str
    Destaque_IPV: str