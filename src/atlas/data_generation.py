from __future__ import annotations

import csv
import random
from collections.abc import Iterable
from datetime import date
from pathlib import Path

import pandas as pd

MODULOS = {
    "Autenticação": {"criticidade": "alta", "risco_base": 1.25},
    "Cadastro": {"criticidade": "moderada", "risco_base": 0.65},
    "Solicitações": {"criticidade": "alta", "risco_base": 1.00},
    "Pagamentos": {"criticidade": "crítica", "risco_base": 1.60},
    "Notificações": {"criticidade": "moderada", "risco_base": 0.55},
    "Relatórios": {"criticidade": "baixa", "risco_base": 0.38},
}

RELEASES = [
    (f"2.{indice}.0", date(2025 + (indice - 1) // 6, ((indice - 1) % 6) * 2 + 1, 15))
    for indice in range(1, 13)
]


def _defeitos(rng: random.Random, risco: float) -> int:
    inteiro = int(risco)
    return max(0, inteiro + int(rng.random() < risco - inteiro) + rng.choice([-1, 0, 0, 1]))


def gerar_registros(seed: int = 42) -> list[dict[str, object]]:
    """Gera uma série temporal sintética e não determinística em relação ao risco."""
    rng = random.Random(seed)
    registros: list[dict[str, object]] = []
    for modulo, perfil in MODULOS.items():
        cobertura_anterior = rng.uniform(58, 86)
        registros_modulo: list[dict[str, object]] = []
        for indice, (versao, data_release) in enumerate(RELEASES, start=1):
            sazonalidade = 1.0 + (0.22 if indice in {4, 8, 12} else 0.0)
            commits = max(4, int(rng.gauss(21 * perfil["risco_base"] * sazonalidade, 7)))
            linhas_adicionadas = max(80, int(rng.gauss(commits * 43, commits * 12)))
            linhas_removidas = max(30, int(rng.gauss(commits * 25, commits * 9)))
            churn = linhas_adicionadas + linhas_removidas
            arquivos = max(3, int(rng.gauss(commits * 1.6, 7)))
            desenvolvedores = max(1, min(9, int(rng.gauss(3.5, 1.5))))
            cobertura = max(
                35,
                min(96, cobertura_anterior + rng.uniform(-7, 6) - 0.002 * max(churn - 1800, 0)),
            )
            complexidade = max(3.2, min(24, rng.gauss(7.2 * perfil["risco_base"], 2.6)))
            testes_executados = max(45, int(rng.gauss(160, 38)))
            testes_instaveis = max(0, int(rng.gauss(perfil["risco_base"] * 2.3, 1.6)))
            testes_falhos = max(0, testes_instaveis + int(rng.gauss(3.5, 2.2)))
            risco_latente = (
                perfil["risco_base"]
                + churn / 2600
                + complexidade / 18
                + max(0, 70 - cobertura) / 26
                + testes_instaveis / 7
                + rng.uniform(-0.9, 0.8)
            )
            defeitos_pre = _defeitos(rng, max(0.2, risco_latente * 1.35))
            defeitos_producao = _defeitos(rng, max(0.08, risco_latente * 0.36))
            incidentes = _defeitos(rng, max(0.05, defeitos_producao * 0.48))
            registro = {
                "release": versao,
                "data_release": data_release.isoformat(),
                "modulo": modulo,
                "criticidade": perfil["criticidade"],
                "commits": commits,
                "linhas_adicionadas": linhas_adicionadas,
                "linhas_removidas": linhas_removidas,
                "churn": churn,
                "arquivos_alterados": arquivos,
                "desenvolvedores": desenvolvedores,
                "defeitos_pre_release": defeitos_pre,
                "defeitos_producao": defeitos_producao,
                "cobertura_percentual": round(cobertura, 1),
                "testes_executados": testes_executados,
                "testes_falhos": testes_falhos,
                "testes_instaveis": testes_instaveis,
                "complexidade_media": round(complexidade, 1),
                "incidentes_30d": incidentes,
                "defeitos_proxima_release": None,
            }
            registros_modulo.append(registro)
            cobertura_anterior = cobertura
        for atual, proximo in zip(registros_modulo, registros_modulo[1:], strict=False):
            atual["defeitos_proxima_release"] = proximo["defeitos_producao"]
        registros.extend(registros_modulo)
    return registros


def criar_dados_brutos(registros: list[dict[str, object]]) -> pd.DataFrame:
    """Insere problemas controlados para as práticas de preparação."""
    bruto = pd.DataFrame(registros).copy()
    bruto.loc[4, "cobertura_percentual"] = None
    bruto.loc[17, "modulo"] = f"{bruto.loc[17, 'modulo']} "
    bruto.loc[29, "data_release"] = pd.to_datetime(bruto.loc[29, "data_release"]).strftime(
        "%d/%m/%Y"
    )
    bruto.loc[41, "criticidade"] = str(bruto.loc[41, "criticidade"]).upper()
    bruto = pd.concat([bruto, bruto.iloc[[11]]], ignore_index=True)
    return bruto


def preparar_dados(bruto: pd.DataFrame) -> pd.DataFrame:
    dados = bruto.copy()
    dados["modulo"] = dados["modulo"].str.strip()
    dados["criticidade"] = dados["criticidade"].str.lower().str.strip()
    dados["data_release"] = pd.to_datetime(
        dados["data_release"], format="mixed", dayfirst=True
    ).dt.strftime("%Y-%m-%d")
    dados = dados.drop_duplicates(subset=["release", "modulo"], keep="first")
    dados["cobertura_percentual"] = dados.groupby("modulo")["cobertura_percentual"].transform(
        lambda serie: serie.interpolate(limit_direction="both")
    )
    return dados.sort_values(["modulo", "data_release"]).reset_index(drop=True)


def escrever_csv(caminho: Path, registros: Iterable[dict[str, object]] | pd.DataFrame) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(registros, pd.DataFrame):
        registros.to_csv(caminho, index=False)
        return
    registros = list(registros)
    with caminho.open("w", encoding="utf-8", newline="") as arquivo:
        writer = csv.DictWriter(arquivo, fieldnames=list(registros[0]))
        writer.writeheader()
        writer.writerows(registros)


def gerar_arquivos_didaticos(root: Path, seed: int = 42) -> tuple[Path, Path]:
    registros = gerar_registros(seed)
    bruto = criar_dados_brutos(registros)
    preparado = preparar_dados(bruto)
    bruto_path = root / "data" / "raw" / "metricas_atlas_raw.csv"
    preparado_path = root / "data" / "processed" / "metricas_atlas.csv"
    escrever_csv(bruto_path, bruto)
    escrever_csv(preparado_path, preparado)
    return bruto_path, preparado_path
