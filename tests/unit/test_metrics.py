import pytest

from atlas.quality.metrics import (
    churn,
    densidade_defeitos,
    indice_didatico_risco,
    nivel_risco,
    taxa_escape,
    taxa_falha_testes,
)


def test_metricas_basicas() -> None:
    assert churn(120, 30) == 150
    assert densidade_defeitos(6, 2) == 3
    assert taxa_escape(2, 10) == 0.2
    assert taxa_falha_testes(5, 100) == 0.05


def test_metricas_tratam_denominador_zero() -> None:
    assert taxa_escape(0, 0) == 0
    assert taxa_falha_testes(0, 0) == 0
    with pytest.raises(ValueError):
        densidade_defeitos(1, 0)
    with pytest.raises(ValueError):
        churn(-1, 2)


def test_indice_didatico_e_classificacao() -> None:
    indice = indice_didatico_risco(
        churn_atual=2000,
        churn_maximo=2000,
        cobertura=50,
        defeitos_producao=5,
        defeitos_maximo=5,
        complexidade=20,
        testes_instaveis=4,
        instaveis_maximo=4,
    )
    assert indice == 87.5
    assert nivel_risco(indice) == "alto"
    assert nivel_risco(50) == "moderado"
    assert nivel_risco(20) == "baixo"
