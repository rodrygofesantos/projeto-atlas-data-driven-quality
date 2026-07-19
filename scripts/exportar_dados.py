from pathlib import Path

import pandas as pd
from sqlalchemy import inspect, text

from atlas.config import ROOT_DIR, settings
from atlas.database import build_engine

if __name__ == "__main__":
    destino = Path(ROOT_DIR / "data" / "exports")
    destino.mkdir(parents=True, exist_ok=True)
    engine = build_engine(settings.database_url)
    with engine.connect() as conexao:
        for tabela in inspect(engine).get_table_names():
            dados = pd.read_sql(text(f'SELECT * FROM "{tabela}"'), conexao)
            dados.to_csv(destino / f"{tabela}.csv", index=False)
    print(f"Tabelas exportadas para {destino}")
