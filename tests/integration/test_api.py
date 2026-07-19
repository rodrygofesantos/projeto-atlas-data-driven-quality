from fastapi.testclient import TestClient


def test_health_e_dados_iniciais(client: TestClient) -> None:
    assert client.get("/health").json() == {"status": "ok", "projeto": "Atlas"}
    modulos = client.get("/modulos")
    assert modulos.status_code == 200
    assert len(modulos.json()) == 6
    assert len(client.get("/releases").json()) == 12


def test_fluxo_usuario_solicitacao_pagamento(client: TestClient) -> None:
    usuario = client.post(
        "/usuarios", json={"nome": "Estudante Atlas", "email": "estudante@example.invalid"}
    )
    assert usuario.status_code == 201
    assert (
        client.post(
            "/usuarios", json={"nome": "Outro Nome", "email": "estudante@example.invalid"}
        ).status_code
        == 409
    )

    modulo_id = client.get("/modulos").json()[0]["id"]
    solicitacao = client.post(
        "/solicitacoes", json={"titulo": "Analisar risco da release", "modulo_id": modulo_id}
    )
    assert solicitacao.status_code == 201
    pagamento = client.post(
        "/pagamentos", json={"solicitacao_id": solicitacao.json()["id"], "valor": "25.50"}
    )
    assert pagamento.status_code == 201
    notificacao = client.post(
        "/notificacoes",
        json={"solicitacao_id": solicitacao.json()["id"], "canal": "sistema"},
    )
    assert notificacao.status_code == 201
    assert client.get("/notificacoes").json()[0]["enviada"] is True


def test_erros_de_referencia(client: TestClient) -> None:
    assert (
        client.post(
            "/solicitacoes", json={"titulo": "Módulo inexistente", "modulo_id": 9999}
        ).status_code
        == 404
    )
    assert (
        client.post("/pagamentos", json={"solicitacao_id": 9999, "valor": "10"}).status_code == 404
    )
    assert (
        client.post("/notificacoes", json={"solicitacao_id": 9999, "canal": "email"}).status_code
        == 404
    )


def test_resumo_de_risco_e_filtro_de_defeitos(client: TestClient) -> None:
    resposta = client.get("/qualidade/resumo-risco")
    assert resposta.status_code == 200
    assert len(resposta.json()) == 6
    assert resposta.json()[0]["indice_didatico"] >= resposta.json()[-1]["indice_didatico"]
    assert "não é um modelo preditivo validado" in resposta.json()[0]["aviso"]
    defeitos = client.get("/defeitos", params={"ambiente": "producao"})
    assert defeitos.status_code == 200
    assert defeitos.json()
    assert {item["ambiente"] for item in defeitos.json()} == {"producao"}
