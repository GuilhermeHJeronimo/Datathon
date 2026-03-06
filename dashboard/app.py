import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd
import plotly.express as px

from src.model_loader import load_pipeline, build_input
from src.score import calculate_score
from src.explain_model import generate_shap_explanation
from src.simulador import simulate_improvement


st.set_page_config(
    page_title="Previsão de Sucesso do Aluno",
    layout="wide"
)

st.title("🎓 Plataforma de Prevenção de Evasão Escolar")

st.markdown(
"""
Sistema de **Inteligência Artificial** para identificar alunos
em risco e apoiar decisões pedagógicas.
"""
)

pipeline = load_pipeline()

# -------------------------
# INPUTS
# -------------------------

st.sidebar.header("Dados do aluno")

ieg = st.sidebar.slider("IEG", 0.0, 10.0, 5.0)
ida = st.sidebar.slider("IDA", 0.0, 10.0, 5.0)
ips = st.sidebar.slider("IPS", 0.0, 10.0, 5.0)
iaa = st.sidebar.slider("IAA", 0.0, 10.0, 5.0)

sample = {
    "IEG": ieg,
    "IDA": ida,
    "IPS": ips,
    "IAA": iaa
}

# -------------------------
# SCORE EDUCACIONAL
# -------------------------

score, risk = calculate_score(ieg, ida, ips, iaa)

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Score Educacional",
        round(score,2)
    )

with col2:

    st.metric(
        "Classificação",
        risk
    )

# -------------------------
# PREDIÇÃO IA
# -------------------------

df = build_input(sample)

pred = pipeline.predict(df)[0]

st.subheader("🤖 Previsão da IA")

st.write("Classe prevista:", pred)

# -------------------------
# EXPLICAÇÃO
# -------------------------

st.subheader("🧠 Explicação da IA")

importance = generate_shap_explanation(df)

fig = px.bar(
    importance.head(10),
    x="impact",
    y="feature",
    orientation="h",
    title="Fatores mais importantes na previsão"
)

st.plotly_chart(fig, width="stretch")

# -------------------------
# SIMULADOR
# -------------------------

st.subheader("🚀 Simulador de melhoria")

improved = simulate_improvement(sample, pipeline)

score2, risk2 = calculate_score(
    improved["IEG"],
    improved["IDA"],
    improved["IPS"],
    improved["IAA"]
)

st.write("Se o aluno melhorar alguns indicadores:")

st.metric(
    "Novo Score",
    round(score2,2)
)

st.metric(
    "Novo risco",
    risk2
)