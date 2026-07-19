import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def executar(comando: list[str]) -> str:
    resultado = subprocess.run(comando, cwd=ROOT, check=True, capture_output=True, text=True)
    return resultado.stdout


if __name__ == "__main__":
    complexidade = executar([sys.executable, "-m", "radon", "cc", "src", "-a", "-s"])
    arquivos = sorted(str(path.relative_to(ROOT)) for path in (ROOT / "src").rglob("*.py"))
    relatorio = {"arquivos_python": arquivos, "complexidade": complexidade}
    destino = ROOT / "data" / "exports" / "metricas_codigo.json"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(relatorio, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Métricas registradas em {destino}")
