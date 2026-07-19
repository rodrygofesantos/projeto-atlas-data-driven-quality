from pathlib import Path

import pandas as pd

from atlas.config import ROOT_DIR
from atlas.data_generation import preparar_dados

if __name__ == "__main__":
    entrada = Path(ROOT_DIR / "data" / "raw" / "metricas_atlas_raw.csv")
    saida = Path(ROOT_DIR / "data" / "processed" / "metricas_atlas.csv")
    dados = preparar_dados(pd.read_csv(entrada))
    saida.parent.mkdir(parents=True, exist_ok=True)
    dados.to_csv(saida, index=False)
    print(f"Dados preparados: {saida} ({len(dados)} registros)")
