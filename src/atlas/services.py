from sqlalchemy import func, select
from sqlalchemy.orm import Session

from atlas.models import MetricaRepositorio, Modulo, Release
from atlas.quality.metrics import indice_didatico_risco, nivel_risco
from atlas.schemas import RiscoModulo


def resumo_risco_ultima_release(session: Session) -> list[RiscoModulo]:
    ultima_release = session.scalar(select(Release).order_by(Release.data_release.desc()).limit(1))
    if ultima_release is None:
        return []
    linhas = session.execute(
        select(MetricaRepositorio, Modulo)
        .join(Modulo, MetricaRepositorio.modulo_id == Modulo.id)
        .where(MetricaRepositorio.release_id == ultima_release.id)
    ).all()
    if not linhas:
        return []
    churn_max = max(metrica.churn for metrica, _ in linhas)
    defeitos_max = max(metrica.defeitos_producao for metrica, _ in linhas)
    instaveis_max = max(metrica.testes_instaveis for metrica, _ in linhas)
    resultado = []
    for metrica, modulo in linhas:
        indice = indice_didatico_risco(
            churn_atual=metrica.churn,
            churn_maximo=churn_max,
            cobertura=metrica.cobertura_percentual,
            defeitos_producao=metrica.defeitos_producao,
            defeitos_maximo=defeitos_max,
            complexidade=metrica.complexidade_media,
            testes_instaveis=metrica.testes_instaveis,
            instaveis_maximo=instaveis_max,
        )
        evidencias = [
            f"churn de {metrica.churn} linhas",
            f"cobertura de {metrica.cobertura_percentual:.1f}%",
            f"{metrica.defeitos_producao} defeito(s) em produção",
            f"complexidade média {metrica.complexidade_media:.1f}",
        ]
        resultado.append(
            RiscoModulo(
                modulo=modulo.nome,
                release=ultima_release.versao,
                indice_didatico=indice,
                nivel=nivel_risco(indice),
                evidencias=evidencias,
            )
        )
    return sorted(resultado, key=lambda item: item.indice_didatico, reverse=True)


def total_registros_qualidade(session: Session) -> int:
    return session.scalar(select(func.count()).select_from(MetricaRepositorio)) or 0
