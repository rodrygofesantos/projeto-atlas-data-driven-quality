from pathlib import Path

import pandas as pd
from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from atlas.database import Base, build_engine, build_session_factory
from atlas.models import (
    Cobertura,
    CommitMetrica,
    Defeito,
    ExecucaoTeste,
    Incidente,
    MetricaRepositorio,
    Modulo,
    Release,
)


def carregar_dados(database_url: str, csv_path: Path, recriar: bool = False) -> None:
    engine = build_engine(database_url)
    if recriar:
        Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    session_factory = build_session_factory(engine)
    dados = pd.read_csv(csv_path)
    with session_factory() as session:
        _limpar_tabelas_qualidade(session)
        modulos = {
            nome: Modulo(nome=nome, criticidade=grupo.iloc[0]["criticidade"])
            for nome, grupo in dados.groupby("modulo")
        }
        releases = {
            versao: Release(
                versao=versao,
                data_release=pd.to_datetime(grupo.iloc[0]["data_release"]).date(),
            )
            for versao, grupo in dados.groupby("release")
        }
        session.add_all([*modulos.values(), *releases.values()])
        session.flush()
        for linha in dados.to_dict(orient="records"):
            modulo_id = modulos[linha["modulo"]].id
            release_id = releases[linha["release"]].id
            session.add(
                CommitMetrica(
                    modulo_id=modulo_id,
                    release_id=release_id,
                    quantidade=int(linha["commits"]),
                    linhas_adicionadas=int(linha["linhas_adicionadas"]),
                    linhas_removidas=int(linha["linhas_removidas"]),
                    arquivos_alterados=int(linha["arquivos_alterados"]),
                    desenvolvedores=int(linha["desenvolvedores"]),
                )
            )
            session.add(
                ExecucaoTeste(
                    modulo_id=modulo_id,
                    release_id=release_id,
                    testes_executados=int(linha["testes_executados"]),
                    testes_falhos=int(linha["testes_falhos"]),
                    testes_instaveis=int(linha["testes_instaveis"]),
                )
            )
            session.add(
                Cobertura(
                    modulo_id=modulo_id,
                    release_id=release_id,
                    percentual=float(linha["cobertura_percentual"]),
                )
            )
            for indice in range(int(linha["defeitos_pre_release"])):
                session.add(
                    Defeito(
                        modulo_id=modulo_id,
                        release_id=release_id,
                        ambiente="teste",
                        severidade=_severidade(indice),
                    )
                )
            for indice in range(int(linha["defeitos_producao"])):
                session.add(
                    Defeito(
                        modulo_id=modulo_id,
                        release_id=release_id,
                        ambiente="producao",
                        severidade=_severidade(indice + 1),
                    )
                )
            for indice in range(int(linha["incidentes_30d"])):
                session.add(
                    Incidente(
                        modulo_id=modulo_id,
                        release_id=release_id,
                        severidade=_severidade(indice + 2),
                    )
                )
            alvo = linha["defeitos_proxima_release"]
            session.add(
                MetricaRepositorio(
                    modulo_id=modulo_id,
                    release_id=release_id,
                    churn=int(linha["churn"]),
                    defeitos_pre_release=int(linha["defeitos_pre_release"]),
                    defeitos_producao=int(linha["defeitos_producao"]),
                    cobertura_percentual=float(linha["cobertura_percentual"]),
                    complexidade_media=float(linha["complexidade_media"]),
                    testes_instaveis=int(linha["testes_instaveis"]),
                    incidentes_30d=int(linha["incidentes_30d"]),
                    defeitos_proxima_release=None if pd.isna(alvo) else int(alvo),
                )
            )
        session.commit()


def _severidade(indice: int) -> str:
    return ("baixa", "moderada", "alta", "crítica")[indice % 4]


def _limpar_tabelas_qualidade(session: Session) -> None:
    for modelo in (
        MetricaRepositorio,
        Incidente,
        Cobertura,
        ExecucaoTeste,
        Defeito,
        CommitMetrica,
        Release,
        Modulo,
    ):
        session.execute(delete(modelo))
    session.commit()


def banco_tem_dados(database_url: str) -> bool:
    engine = build_engine(database_url)
    Base.metadata.create_all(engine)
    with build_session_factory(engine)() as session:
        return session.scalar(select(Modulo.id).limit(1)) is not None
