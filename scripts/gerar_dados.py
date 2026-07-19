from atlas.config import ROOT_DIR, settings
from atlas.data_generation import gerar_arquivos_didaticos

if __name__ == "__main__":
    bruto, preparado = gerar_arquivos_didaticos(ROOT_DIR, settings.seed)
    print(f"Dados brutos: {bruto}")
    print(f"Dados preparados: {preparado}")
