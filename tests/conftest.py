from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from atlas.data_generation import gerar_arquivos_didaticos
from atlas.main import create_app
from atlas.seed import carregar_dados


@pytest.fixture
def database_url(tmp_path: Path) -> str:
    root = tmp_path / "projeto"
    _, preparado = gerar_arquivos_didaticos(root, seed=42)
    url = f"sqlite:///{tmp_path / 'teste.db'}"
    carregar_dados(url, preparado, recriar=True)
    return url


@pytest.fixture
def client(database_url: str) -> Iterator[TestClient]:
    with TestClient(create_app(database_url)) as test_client:
        yield test_client
