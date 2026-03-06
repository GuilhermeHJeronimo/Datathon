FEATURE_TRANSLATION = {
    "num__Matem": "Desempenho em Matemática",
    "num__Portug": "Desempenho em Português",
    "num__INDE 22": "Índice de desenvolvimento educacional (INDE)",
    "num__IEG": "Indicador de engajamento escolar",
    "num__IPS": "Indicador psicossocial",
    "num__IDA": "Indicador de aprendizagem",
    "num__IPV": "Indicador de participação em atividades",
    "num__IAA": "Indicador de assiduidade",
    "num__Cg": "Coeficiente geral",
    "num__Cf": "Coeficiente final",
    "num__Ct": "Coeficiente total"
}


def translate_feature(feature_name):
    """
    Traduz nomes técnicos das features para linguagem educacional
    """

    for key in FEATURE_TRANSLATION:
        if key in feature_name:
            return FEATURE_TRANSLATION[key]

    return feature_name.replace("num__", "").replace("cat__", "")