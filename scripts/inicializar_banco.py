from pathlib import Path

from atlas.config import ROOT_DIR, settings
from atlas.data_generation import gerar_arquivos_didaticos
from atlas.seed import carregar_dados

if __name__ == "__main__":
    csv_path = Path(ROOT_DIR / "data" / "processed" / "metricas_atlas.csv")
    if not csv_path.exists():
        gerar_arquivos_didaticos(ROOT_DIR, settings.seed)
    carregar_dados(settings.database_url, csv_path, recriar=True)
    print(f"Banco local criado: {settings.database_url}")
