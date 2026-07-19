import argparse
from pathlib import Path

from atlas.config import ROOT_DIR, settings
from atlas.data_generation import gerar_arquivos_didaticos
from atlas.seed import carregar_dados


def main() -> None:
    parser = argparse.ArgumentParser(description="Utilitários locais do Projeto Atlas")
    subparsers = parser.add_subparsers(dest="comando", required=True)
    gerar = subparsers.add_parser("gerar-dados", help="Gera os CSVs sintéticos")
    gerar.add_argument("--seed", type=int, default=settings.seed)
    banco = subparsers.add_parser("init-db", help="Cria e carrega o banco SQLite")
    banco.add_argument("--recriar", action="store_true")
    argumentos = parser.parse_args()
    if argumentos.comando == "gerar-dados":
        bruto, preparado = gerar_arquivos_didaticos(ROOT_DIR, argumentos.seed)
        print(f"Dados gerados: {bruto} e {preparado}")
    elif argumentos.comando == "init-db":
        preparado = Path(ROOT_DIR / "data" / "processed" / "metricas_atlas.csv")
        if not preparado.exists():
            gerar_arquivos_didaticos(ROOT_DIR, settings.seed)
        carregar_dados(settings.database_url, preparado, recriar=argumentos.recriar)
        print(f"Banco inicializado em {settings.database_url}")


if __name__ == "__main__":
    main()
