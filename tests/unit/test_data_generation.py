from pathlib import Path

import pandas as pd

from atlas.data_generation import gerar_arquivos_didaticos, gerar_registros


def test_geracao_e_deterministica() -> None:
    assert gerar_registros(42) == gerar_registros(42)
    assert gerar_registros(42) != gerar_registros(43)


def test_dados_preparados_removem_problemas_controlados(tmp_path: Path) -> None:
    bruto_path, preparado_path = gerar_arquivos_didaticos(tmp_path, seed=42)
    bruto = pd.read_csv(bruto_path)
    preparado = pd.read_csv(preparado_path)
    assert len(bruto) == 73
    assert len(preparado) == 72
    assert preparado["cobertura_percentual"].notna().all()
    assert preparado["modulo"].str.strip().equals(preparado["modulo"])
    assert not preparado.duplicated(["release", "modulo"]).any()


def test_alvo_representa_release_seguinte() -> None:
    dados = pd.DataFrame(gerar_registros(42)).sort_values(["modulo", "data_release"])
    for _, grupo in dados.groupby("modulo"):
        esperado = grupo["defeitos_producao"].shift(-1)
        observado = grupo["defeitos_proxima_release"]
        assert observado.fillna(-1).equals(esperado.fillna(-1))
