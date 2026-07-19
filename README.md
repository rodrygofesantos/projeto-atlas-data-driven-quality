# Projeto Atlas — Engenharia de Qualidade Orientada por Dados

Laboratório prático da disciplina **Fundamentos da Engenharia de Qualidade Orientada por
Dados**, desenvolvido em Python com API FastAPI e banco SQLite local.

O Projeto Atlas representa uma plataforma fictícia de serviços digitais. Seu código, testes e
dados sintéticos permitem investigar como mudanças, defeitos, cobertura, complexidade e
incidentes podem apoiar decisões de qualidade — sem transformar correlações em certezas.

> Todo o conteúdo é educacional. Os dados, usuários, equipes, defeitos e incidentes são
> sintéticos e não representam pessoas ou organizações reais.

## Sumário

- [Escolha sua rota](#escolha-sua-rota)
- [Pré-requisitos](#pré-requisitos)
- [Instalação rápida](#instalação-rápida)
- [Instalação passo a passo](#instalação-passo-a-passo)
- [Primeira execução](#primeira-execução)
- [Banco de dados local](#banco-de-dados-local)
- [Estrutura do projeto](#estrutura-do-projeto)
- [Dados do Projeto Atlas](#dados-do-projeto-atlas)
- [Testes e análises de qualidade](#testes-e-análises-de-qualidade)
- [Percurso na disciplina](#percurso-na-disciplina)
- [Notebooks](#notebooks)
- [Atividades práticas](#atividades-práticas)
- [Uso responsável da IA](#uso-responsável-da-ia)
- [Glossário](#glossário)
- [Solução de problemas](#solução-de-problemas)
- [Referências](#referências)
- [Licença](#licença)

## Escolha sua rota

Este README atende a dois perfis. As rotas usam os mesmos comandos; muda apenas o nível de
explicação.

### Rota rápida — já tenho experiência

Siga diretamente a [instalação rápida](#instalação-rápida). Em seguida:

1. abra a documentação da API em `http://127.0.0.1:8000/docs`;
2. execute `pytest --cov=atlas --cov-report=term-missing`;
3. abra os notebooks na ordem sugerida ou escolha o tema da aula;
4. consulte `data/dicionario_dados.csv` antes de modelar;
5. preserve a separação temporal ao utilizar `defeitos_proxima_release`.

### Rota guiada — estou começando ou em transição

Comece em [pré-requisitos](#pré-requisitos) e siga a
[instalação passo a passo](#instalação-passo-a-passo). Cada etapa explica:

- o que o comando faz;
- qual resultado esperar;
- como confirmar que funcionou;
- o que verificar quando ocorrer um erro.

Você não precisa conhecer FastAPI, SQLite ou ciência de dados antes de iniciar. Conhecimentos
de programação ajudam, mas as atividades foram organizadas de forma progressiva.

## Pré-requisitos

| Recurso | Para que serve | Como verificar |
|---|---|---|
| Python 3.12 ou superior | Executar a aplicação e as análises | `python --version` |
| Git | Baixar e versionar o projeto | `git --version` |
| Terminal | Executar os comandos | Terminal, PowerShell ou terminal do editor |
| Editor de código | Ler e editar os arquivos | VS Code, PyCharm ou equivalente |

Conceitos úteis:

- **terminal:** janela em que digitamos comandos;
- **repositório:** pasta versionada pelo Git;
- **ambiente virtual:** área isolada para instalar as dependências do projeto;
- **dependência:** biblioteca externa usada pela aplicação;
- **SQLite:** banco de dados armazenado em um arquivo local, sem servidor separado.

<details>
<summary>Meu computador usa o comando python3 em vez de python</summary>

Substitua `python` por `python3` nos comandos deste README. No Windows, o inicializador `py`
também pode ser usado: `py -m venv .venv`.

</details>

## Instalação rápida

```bash
git clone https://github.com/rodrygofesantos/projeto-atlas-data-driven-quality.git
cd projeto-atlas-data-driven-quality
python -m venv .venv
```

Ative o ambiente virtual.

macOS ou Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Instale, gere os dados e inicialize o banco:

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev,data]"
python scripts/gerar_dados.py
python scripts/validar_dados.py
python scripts/inicializar_banco.py
```

Execute a API:

```bash
python -m uvicorn atlas.main:app --reload
```

Acesse `http://127.0.0.1:8000/docs`.

## Instalação passo a passo

### 1. Baixe o repositório

```bash
git clone https://github.com/rodrygofesantos/projeto-atlas-data-driven-quality.git
cd projeto-atlas-data-driven-quality
```

O primeiro comando cria uma cópia local. O segundo entra na pasta. Para conferir:

```bash
git status
```

O resultado deve mencionar a branch `main` e não deve indicar arquivos modificados.

### 2. Crie um ambiente virtual

```bash
python -m venv .venv
```

Esse comando cria a pasta `.venv`. Ela isola as bibliotecas do Projeto Atlas das demais
instalações do computador.

### 3. Ative o ambiente

macOS ou Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Quando o ambiente está ativo, o terminal normalmente mostra `(.venv)` no início da linha.

### 4. Instale as dependências

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev,data]"
```

O parâmetro `-e` instala o projeto em modo editável. Os grupos `dev` e `data` adicionam testes,
lint, notebooks, gráficos e aprendizado de máquina.

### 5. Gere e valide os dados

```bash
python scripts/gerar_dados.py
python scripts/validar_dados.py
```

O primeiro comando produz uma versão bruta e outra preparada. O segundo verifica colunas,
duplicidades, intervalos, valores obrigatórios e coerência temporal do alvo.

Saída esperada do segundo comando:

```text
Dados válidos: .../data/processed/metricas_atlas.csv
```

### 6. Inicialize o banco

```bash
python scripts/inicializar_banco.py
```

O comando cria `var/atlas.db`, monta as tabelas e carrega os dados sintéticos. Ele pode ser
executado novamente para recriar o laboratório desde o início.

### 7. Inicie a API

```bash
python -m uvicorn atlas.main:app --reload
```

Mantenha esse terminal aberto. A opção `--reload` reinicia a aplicação quando o código muda.
Para encerrar, pressione `Ctrl+C`.

## Primeira execução

Com a API em execução, abra:

- documentação interativa: `http://127.0.0.1:8000/docs`;
- verificação de saúde: `http://127.0.0.1:8000/health`;
- módulos: `http://127.0.0.1:8000/modulos`;
- resumo didático de risco: `http://127.0.0.1:8000/qualidade/resumo-risco`.

Resposta esperada em `/health`:

```json
{"status":"ok","projeto":"Atlas"}
```

O resumo de risco usa uma heurística transparente para discussão em sala. Ele **não é um
modelo preditivo validado** e não deve ser usado como decisão automática.

## Banco de dados local

O SQLite armazena todo o banco em `var/atlas.db`. Não há servidor, usuário, senha ou serviço
em nuvem. O arquivo é ignorado pelo Git porque pode ser reproduzido a qualquer momento.

Comandos principais:

```bash
# Recriar o banco
python scripts/inicializar_banco.py

# Exportar todas as tabelas para CSV
python scripts/exportar_dados.py
```

As exportações são gravadas em `data/exports/` e também não são versionadas.

Tabelas de negócio: `usuarios`, `solicitacoes`, `pagamentos`, `notificacoes` e `eventos`.

Tabelas de qualidade: `modulos`, `commits`, `releases`, `defeitos`, `execucoes_testes`,
`cobertura`, `incidentes` e `metricas_repositorio`.

## Estrutura do projeto

```text
src/atlas/             aplicação, API, banco e métricas
tests/                 testes unitários e de integração
data/raw/              dados com problemas controlados
data/processed/        dados preparados de forma reproduzível
data/dicionario_dados.csv
scripts/               geração, validação, banco e exportação
notebooks/             práticas progressivas da disciplina
atividades/            desafios das três unidades
prompts/               modelos para atividades com IA
reports/               modelo de relatório técnico
.github/workflows/     integração contínua
```

O arquivo `AGENTS.md` registra comandos e limites para futuras contribuições apoiadas pelo
Codex. Existe somente este `README.md` no repositório.

## Dados do Projeto Atlas

O conjunto preparado possui seis módulos acompanhados ao longo de 12 releases:

- Autenticação;
- Cadastro;
- Solicitações;
- Pagamentos;
- Notificações;
- Relatórios.

Cada linha representa a combinação de um módulo com uma release. As variáveis incluem
commits, linhas alteradas, churn, arquivos, desenvolvedores anônimos, defeitos, cobertura,
testes, complexidade e incidentes.

### Dados brutos

`data/raw/metricas_atlas_raw.csv` contém problemas intencionais:

- valor ausente;
- registro duplicado;
- espaço adicional em categoria;
- formato de data diferente;
- variação de maiúsculas e minúsculas.

Eles existem para as práticas de coleta e preparação. Não os corrija manualmente.

### Dados preparados

`data/processed/metricas_atlas.csv` é produzido pelo código. Ele contém uma linha por módulo e
release, sem duplicidade na chave composta. A seed padrão é `42`, garantindo reprodução.

### Variável-alvo

`defeitos_proxima_release` representa a quantidade de defeitos em produção na release seguinte.
A última observação de cada módulo não possui esse valor, pois ainda não existe release futura.

Nunca use dados coletados após a liberação como entrada para prever um evento daquela mesma
liberação. Esse erro é chamado **vazamento de dados** e pode criar desempenho artificialmente
alto.

O significado, a origem e o risco de vazamento de cada campo estão em
`data/dicionario_dados.csv`.

## Testes e análises de qualidade

Execute toda a suíte:

```bash
pytest
```

Ao final da execução, o pytest cria `reports/relatorio_testes.xml` no formato JUnit. O arquivo
registra os testes executados, seus resultados e a duração de cada um, sem exigir plugins
adicionais. Editores e ferramentas de integração contínua conseguem abrir esse formato.

Execute com cobertura:

```bash
pytest --cov=atlas --cov-report=term-missing
```

Execute apenas um arquivo:

```bash
pytest tests/unit/test_metrics.py
```

Verifique lint e formatação:

```bash
ruff check .
ruff format --check .
```

Colete complexidade do código:

```bash
python scripts/coletar_metricas.py
```

Valide dados e notebooks:

```bash
python scripts/validar_dados.py
python scripts/validar_notebooks.py
```

Cobertura informa quais linhas foram executadas pelos testes; não demonstra, sozinha, que os
testes são relevantes ou que o software não possui defeitos.

## Percurso na disciplina

| Unidade | Questão central | Recursos principais |
|---|---|---|
| I — Fundamentos | Como transformar rastros técnicos em evidências? | dados brutos, EDA, mineração e métricas |
| II — IA e testes | Como estimar risco e otimizar testes sem vazamento? | notebooks preditivos, cobertura e prompts |
| III — Automação e ética | Como apoiar decisões sem retirar a responsabilidade humana? | decisão de release, quality bot e relatório |

O mesmo caso evolui ao longo da disciplina. A branch principal contém pontos de partida e
perguntas, mas não entrega os gabaritos completos.

## Notebooks

| Arquivo | Objetivo | Conhecimento prévio |
|---|---|---|
| `01_coleta_preparacao.ipynb` | localizar e tratar problemas dos dados brutos | Python básico ou acompanhamento guiado |
| `02_analise_exploratoria.ipynb` | explorar distribuições e relações | pandas básico |
| `03_mineracao_repositorio.ipynb` | selecionar rastros para uma pergunta de qualidade | conceitos de Git e testes |
| `04_metricas_indicadores.ipynb` | combinar evidências e priorizar investigação | métricas de qualidade |
| `05_predicao_defeitos.ipynb` | criar linha de base com divisão temporal | introdução a aprendizado de máquina |
| `06_priorizacao_testes.ipynb` | distribuir esforço de testes pelo risco | testes de software |
| `07_decisao_release.ipynb` | produzir decisão rastreável | conteúdos anteriores |

Para abrir:

```bash
jupyter notebook
```

Escolha a pasta `notebooks/` no navegador. Execute as células na ordem, usando `Shift+Enter`.

## Atividades práticas

As atividades estão separadas por unidade. Cada uma define problema, evidências e entrega.

- Unidade I: análise de risco com métricas;
- Unidade II: predição e priorização de testes;
- Unidade III: decisão de release e governança.

Use o modelo `reports/modelo_relatorio_tecnico.md` para registrar a decisão. A resposta deve
separar fatos observados, interpretação, limitações e recomendação.

## Uso responsável da IA

Os arquivos em `prompts/` ajudam a iniciar análises com IA. Antes de aceitar uma resposta:

1. confirme cada cálculo;
2. localize nos dados cada evidência mencionada;
3. verifique se a resposta inventou informação;
4. procure afirmações causais sem sustentação;
5. registre limitações e dados ausentes;
6. mantenha uma pessoa responsável pela decisão.

Não envie dados pessoais, credenciais ou conteúdo institucional sigiloso a ferramentas de IA.
Uma boa resposta pode estar bem escrita e ainda assim estar errada.

## Glossário

| Termo | Definição neste projeto |
|---|---|
| API | interface que permite consultar ou registrar dados por endereços chamados endpoints |
| Banco de dados | estrutura organizada para armazenar e relacionar informações |
| Branch | linha independente de trabalho no Git |
| Churn | soma das linhas adicionadas e removidas em uma mudança |
| Cobertura | proporção do código executada durante os testes |
| Commit | registro versionado de uma alteração |
| Defeito escapado | defeito encontrado depois da liberação |
| Dependência | biblioteca utilizada pelo projeto |
| Endpoint | endereço que representa uma operação da API |
| Indicador preditivo | sinal associado a um resultado futuro, não uma certeza |
| Release | versão disponibilizada do software |
| Repositório | conjunto versionado de código, dados e documentação |
| SQLite | banco relacional local contido em um arquivo |
| Teste de integração | verifica a interação entre componentes |
| Teste unitário | verifica uma unidade pequena de comportamento |
| Variável-alvo | resultado que um modelo tenta estimar |
| Vazamento de dados | uso indevido de informação futura durante o treinamento ou avaliação |

## Solução de problemas

### `python` não foi encontrado

Teste `python3 --version` ou, no Windows, `py --version`. Confirme se o Python foi adicionado ao
PATH durante a instalação.

### O ambiente virtual não aparece no terminal

Ative-o novamente. No PowerShell, se a execução de scripts estiver bloqueada, consulte a
política da sua instituição antes de alterá-la. Também é possível usar o terminal do editor.

### `ModuleNotFoundError`

Confirme que o ambiente está ativo e repita:

```bash
python -m pip install -e ".[dev,data]"
```

### O banco não foi criado

Execute `python scripts/inicializar_banco.py` a partir da raiz do repositório. Confirme a
existência da pasta `var/` e sua permissão de escrita.

### A porta 8000 está ocupada

Use outra porta:

```bash
python -m uvicorn atlas.main:app --reload --port 8001
```

Depois, acesse `http://127.0.0.1:8001/docs`.

### O notebook não encontra os dados

Inicie o Jupyter na raiz do repositório. Selecione o ambiente virtual como kernel.

### Um teste falhou

Leia a primeira falha completa, confirme se os dados foram regenerados e execute o teste
isoladamente com `pytest caminho/do/teste.py -vv`.

## Referências

As referências abaixo são oficiais ou publicações técnicas recentes. Acesso em: 19 jul. 2026.

- AHASANUZZAMAN, Md et al. *Predicting post-release defects with knowledge units of
  programming languages: an empirical study*. 2024. Disponível em:
  <https://arxiv.org/abs/2412.02907>.
- FASTAPI. *FastAPI documentation*. Disponível em: <https://fastapi.tiangolo.com/tutorial/>.
- INTERNATIONAL ORGANIZATION FOR STANDARDIZATION. *ISO/IEC 25010:2023: Systems and software
  engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product
  quality model*. Geneva: ISO, 2023.
- PANDAS DEVELOPMENT TEAM. *pandas user guide*. Disponível em:
  <https://pandas.pydata.org/docs/user_guide/index.html>.
- PYTHON SOFTWARE FOUNDATION. *Python 3 documentation: virtual environments and packages*.
  Disponível em: <https://docs.python.org/3/tutorial/venv.html>.
- PYTHON SOFTWARE FOUNDATION. *sqlite3 — DB-API 2.0 interface for SQLite databases*.
  Disponível em: <https://docs.python.org/3/library/sqlite3.html>.
- RAMÍREZ CATAÑO, Carlos Andrés; ITOH, Makoto. *Breaking new ground in software defect
  prediction: introducing practical and actionable metrics with superior predictive power for
  enhanced decision-making*. 2025. Disponível em: <https://arxiv.org/abs/2508.04408>.
- SCIKIT-LEARN DEVELOPERS. *TimeSeriesSplit*. Disponível em:
  <https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html>.
- SQLALCHEMY AUTHORS. *SQLAlchemy unified tutorial*. Disponível em:
  <https://docs.sqlalchemy.org/en/20/tutorial/>.
- SQLITE CONSORTIUM. *About SQLite*. 2025. Disponível em: <https://sqlite.org/about.html>.

## Licença

O código está disponível sob a [Licença MIT](LICENSE). O material é oferecido para fins
educacionais, sem garantia de adequação a decisões reais de produção.
