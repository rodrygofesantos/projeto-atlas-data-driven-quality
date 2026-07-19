from pathlib import Path

import pandas as pd

from atlas.config import ROOT_DIR

COLUNAS = {
    "release",
    "data_release",
    "modulo",
    "criticidade",
    "commits",
    "linhas_adicionadas",
    "linhas_removidas",
    "churn",
    "arquivos_alterados",
    "desenvolvedores",
    "defeitos_pre_release",
    "defeitos_producao",
    "cobertura_percentual",
    "testes_executados",
    "testes_falhos",
    "testes_instaveis",
    "complexidade_media",
    "incidentes_30d",
    "defeitos_proxima_release",
}


def validar(caminho: Path) -> list[str]:
    dados = pd.read_csv(caminho)
    erros: list[str] = []
    faltantes = COLUNAS - set(dados.columns)
    if faltantes:
        erros.append(f"Colunas ausentes: {sorted(faltantes)}")
    if dados.duplicated(["release", "modulo"]).any():
        erros.append("Existem duplicidades por release e módulo")
    obrigatorias = COLUNAS - {"defeitos_proxima_release"}
    if dados[list(obrigatorias)].isna().any().any():
        erros.append("Existem valores ausentes em campos obrigatórios")
    if not dados["cobertura_percentual"].between(0, 100).all():
        erros.append("Cobertura fora do intervalo de 0 a 100")
    numericas_nao_negativas = [
        "commits",
        "linhas_adicionadas",
        "linhas_removidas",
        "churn",
        "defeitos_pre_release",
        "defeitos_producao",
        "testes_executados",
        "testes_falhos",
        "testes_instaveis",
        "incidentes_30d",
    ]
    if (dados[numericas_nao_negativas] < 0).any().any():
        erros.append("Existem valores negativos em métricas de contagem")
    for _, grupo in dados.sort_values("data_release").groupby("modulo"):
        alvo_esperado = grupo["defeitos_producao"].shift(-1)
        if not grupo["defeitos_proxima_release"].fillna(-1).equals(alvo_esperado.fillna(-1)):
            erros.append("Alvo temporal inconsistente")
            break
    return erros


if __name__ == "__main__":
    caminho = Path(ROOT_DIR / "data" / "processed" / "metricas_atlas.csv")
    erros = validar(caminho)
    if erros:
        raise SystemExit("\n".join(erros))
    print(f"Dados válidos: {caminho}")
