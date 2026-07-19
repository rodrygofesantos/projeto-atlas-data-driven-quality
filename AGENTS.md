# Orientações para agentes

## Objetivo

Este repositório é um laboratório didático em Python para a disciplina Fundamentos da
Engenharia de Qualidade Orientada por Dados. Preserve a clareza para uma turma heterogênea.

## Comandos

- Instalar: `python -m pip install -e ".[dev,data]"`
- Gerar dados: `python scripts/gerar_dados.py`
- Inicializar banco: `python scripts/inicializar_banco.py`
- Testar: `pytest --cov=atlas --cov-report=term-missing`
- Lint: `ruff check .`
- Formatar: `ruff format --check .`
- Validar dados: `python scripts/validar_dados.py`

## Convenções

- Python 3.12+, type hints e nomes de domínio em português sem acentos.
- SQLite local; testes sempre usam banco temporário.
- Dados educacionais devem ser sintéticos, determinísticos e livres de dados pessoais.
- Não altere a seed, o esquema ou as regras de geração sem atualizar testes e documentação.
- Não coloque gabaritos completos na branch principal.
- Há exatamente um `README.md` em todo o repositório.

## Pronto significa

Testes, cobertura, lint, formatação, validação de dados e exemplos do README foram executados.
Nenhum segredo, banco local ou dado pessoal foi versionado.

