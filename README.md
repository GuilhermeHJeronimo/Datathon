<div align="center">

# 🎓 Plataforma de Prevenção de Evasão Escolar com IA

**Solução desenvolvida para o Datathon Passos Mágicos**

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![SHAP](https://img.shields.io/badge/SHAP-Explainable_AI-00BFFF?style=for-the-badge)](https://shap.readthedocs.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

*Prevendo riscos educacionais, orientando intervenções e tornando a IA transparente para educadores.*

</div>

---

## 📌 Visão Geral

Esta plataforma utiliza **Machine Learning** e **Explainable AI** para prever o risco educacional de alunos, identificar fatores críticos de desempenho e simular o impacto de intervenções pedagógicas — tudo em uma interface interativa e acessível a educadores e gestores.

A solução foi construída com foco em **transparência algorítmica**, **usabilidade** e **impacto social real**, alinhada à missão da Associação Passos Mágicos de transformar vidas por meio da educação.

---

## 🎯 Objetivos

- 🔮 **Prever** o risco educacional de alunos com base em indicadores pedagógicos
- 🔍 **Identificar** os principais fatores que influenciam o desempenho
- 💡 **Explicar** as decisões do modelo de forma interpretável (XAI)
- 🧪 **Simular** o impacto de intervenções pedagógicas antes de aplicá-las
- 📊 **Apoiar** decisões educacionais fundamentadas em dados

---

## 🧱 Arquitetura da Solução

```
passos-magicos/
│
├── dashboard/
│   └── app.py                  # Aplicação principal Streamlit
│
├── models/
│   └── modelo_treinado.joblib  # Modelo de ML serializado
│
├── data/
│   └── dataset.csv             # Base de dados educacional
│
├── notebooks/
│   └── eda_e_treinamento.ipynb # Exploração e treinamento
│
├── requirements.txt
└── README.md
```

---

## 🧩 Módulos da Plataforma

### 📊 1. Score Educacional
Calcula um score composto a partir dos indicadores pedagógicos do aluno e o classifica em faixas de risco:

| Classificação | Descrição |
|---|---|
| 🟢 Baixo Risco | Desempenho satisfatório |
| 🟡 Médio Risco | Requer atenção e acompanhamento |
| 🔴 Alto Risco | Intervenção pedagógica urgente |

> Indicadores utilizados: **IEG · IDA · IPS · IAA**

---

### 🤖 2. Previsão com Inteligência Artificial
Modelo de **Machine Learning (Scikit-learn)** treinado sobre dados históricos de desempenho, capaz de prever:
- A classe de desempenho do aluno
- O nível de risco educacional estimado

---

### 🔍 3. Explicabilidade da IA (XAI)
Implementação de **SHAP (SHapley Additive Explanations)** para tornar o modelo interpretável:
- Visualização do impacto de cada variável na decisão
- Identificação dos fatores mais determinantes por aluno
- Construção de confiança entre educadores e o modelo

---

### 🚀 4. Simulador de Intervenção Pedagógica
Ferramenta interativa que permite ao educador:
- Ajustar os indicadores do aluno manualmente
- Recalcular o score e a classificação de risco em tempo real
- Identificar qual intervenção gera o maior impacto positivo

---

## 🛠️ Stack Tecnológica

| Categoria | Tecnologias |
|---|---|
| Linguagem | Python 3.10+ |
| Machine Learning | Scikit-learn |
| Dados | Pandas, NumPy |
| Visualização | Plotly, Matplotlib, Seaborn |
| Explainable AI | SHAP |
| Interface Web | Streamlit |
| Persistência | Joblib |

---

## ⚙️ Como Executar

### Pré-requisitos
- Python 3.10 ou superior
- Git instalado

### Passo a passo

```bash
# 1. Clonar o repositório
git clone <link-do-repositorio>
cd passos-magicos

# 2. Criar e ativar o ambiente virtual
python -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate

# 3. Instalar as dependências
pip install -r requirements.txt

# 4. Executar o dashboard
streamlit run dashboard/app.py
```

Acesse em: `http://localhost:8501`

---

## 🔬 Metodologia

O projeto segue o fluxo padrão de ciência de dados aplicada:

```
Coleta e Exploração dos Dados
        ↓
Limpeza e Feature Engineering
        ↓
Treinamento e Avaliação do Modelo
        ↓
Implementação de Explicabilidade (SHAP)
        ↓
Construção do Dashboard Interativo
        ↓
Validação com Stakeholders Educacionais
```

---

## 📈 Impacto Esperado

| Problema | Como a plataforma atua |
|---|---|
| Evasão escolar silenciosa | Detecção precoce de alunos em risco |
| Intervenções tardias | Simulação de cenários antes da ação |
| IA como "caixa preta" | Explicabilidade via SHAP |
| Decisões sem dados | Dashboard acessível a não-técnicos |

---

## 👨‍💻 Autor

<div align="center">

**Guilherme Jeronimo**

Desenvolvido para o **Datathon Passos Mágicos**

</div>

---

<div align="center">

*"Educação é a arma mais poderosa que você pode usar para mudar o mundo." — Nelson Mandela*

</div>
