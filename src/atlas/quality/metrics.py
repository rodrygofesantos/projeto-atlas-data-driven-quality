def churn(linhas_adicionadas: int, linhas_removidas: int) -> int:
    """Volume total de linhas alteradas."""
    if linhas_adicionadas < 0 or linhas_removidas < 0:
        raise ValueError("Linhas adicionadas e removidas não podem ser negativas")
    return linhas_adicionadas + linhas_removidas


def densidade_defeitos(defeitos: int, milhares_linhas: float) -> float:
    if milhares_linhas <= 0:
        raise ValueError("O tamanho do módulo deve ser maior que zero")
    return defeitos / milhares_linhas


def taxa_escape(defeitos_producao: int, total_defeitos: int) -> float:
    if total_defeitos <= 0:
        return 0.0
    return defeitos_producao / total_defeitos


def taxa_falha_testes(testes_falhos: int, testes_executados: int) -> float:
    if testes_executados <= 0:
        return 0.0
    return testes_falhos / testes_executados


def indice_didatico_risco(
    *,
    churn_atual: int,
    churn_maximo: int,
    cobertura: float,
    defeitos_producao: int,
    defeitos_maximo: int,
    complexidade: float,
    testes_instaveis: int,
    instaveis_maximo: int,
) -> float:
    """Índice heurístico transparente para priorização em sala, não para produção."""
    componentes = (
        25 * churn_atual / max(churn_maximo, 1),
        25 * max(0, 100 - cobertura) / 100,
        20 * defeitos_producao / max(defeitos_maximo, 1),
        15 * min(complexidade / 20, 1),
        15 * testes_instaveis / max(instaveis_maximo, 1),
    )
    return round(min(sum(componentes), 100), 1)


def nivel_risco(indice: float) -> str:
    if indice >= 65:
        return "alto"
    if indice >= 40:
        return "moderado"
    return "baixo"
