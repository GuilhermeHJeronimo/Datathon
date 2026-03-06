def calculate_score(ieg, ida, ips, iaa):

    score = (
        0.35 * ieg +
        0.30 * ida +
        0.20 * ips +
        0.15 * iaa
    )

    if score >= 7:
        risk = "Baixo risco"
    elif score >= 5:
        risk = "Médio risco"
    else:
        risk = "Alto risco"

    return score, risk