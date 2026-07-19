from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]


if __name__ == "__main__":
    notebooks = sorted((ROOT / "notebooks").glob("*.ipynb"))
    if not notebooks:
        raise SystemExit("Nenhum notebook encontrado")
    for caminho in notebooks:
        notebook = nbformat.read(caminho, as_version=4)
        nbformat.validate(notebook)
        if not notebook.cells or notebook.cells[0].cell_type != "markdown":
            raise SystemExit(f"Notebook sem introdução: {caminho}")
    print(f"Notebooks válidos: {len(notebooks)}")
