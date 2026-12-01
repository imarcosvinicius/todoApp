# TodoApp

API RESTful de gerenciamento de tarefas construída com **Python 3.13**, **FastAPI**, **SQLAlchemy 2.x** e **Pydantic V2**, utilizando **[uv](https://docs.astral.sh/uv/)** para gerenciamento de ambiente e dependências.

---

## 🎯 Sobre o Projeto

Projeto backend focado em boas práticas modernas do ecossistema Python, aplicando separação de responsabilidades, tipagem estática rigorosa e modularização por domínio:

- **Modularização de rotas** via `APIRouter` (`todos` e estrutura inicial de `auth`).
- **Persistência moderna** com SQLAlchemy 2.x (`DeclarativeBase`, `Mapped`, `mapped_column` e queries com `select()`).
- **Validação e serialização** de entrada e saída com Pydantic V2 (`ConfigDict(from_attributes=True)` e `model_validate`).
- **Ciclo de vida controlado** com `lifespan` para inicialização do banco e injeção de dependência (`get_db` via `Annotated`) com encerramento seguro de sessões.

---

## 🛠️ Stack Tecnológica

- **Linguagem:** Python >= 3.13
- **Gerenciador de Pacotes e Build:** [uv](https://github.com/astral-sh/uv) (`uv_build`)
- **Framework Web:** FastAPI (`fastapi[standard]`)
- **ORM & Banco de Dados:** SQLAlchemy 2.x com SQLite local
- **Validação de Dados:** Pydantic V2

---

## 🚀 Como Executar

### Pré-requisitos
- [uv](https://docs.astral.sh/uv/getting-started/installation/) instalado (o próprio `uv` gerencia o Python 3.13 definido em `.python-version`).

### 1. Clonar o repositório
```bash
git clone <URL_DO_REPOSITORIO>
cd todoApp
```

### 2. Instalar dependências
```bash
uv sync
```

### 3. Iniciar o servidor de desenvolvimento
```bash
uv run fastapi dev src/todoapp/main.py
```

A aplicação ficará disponível em `http://127.0.0.1:8000` e o banco SQLite (`todos.db`) será inicializado automaticamente na raiz do projeto no startup.

---

## 📖 Documentação da API (OpenAPI)

A especificação completa de rotas, parâmetros, códigos de status e contratos de entrada/saída é gerada automaticamente pelo FastAPI (fonte única de verdade):

- **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 📂 Estrutura Atual

```text
src/todoapp/
├── routers/
│   ├── __init__.py
│   ├── auth.py     # Roteador inicial de autenticação
│   └── todos.py    # Roteador de operações de tarefas
├── database.py     # Configuração do SQLite, Engine, SessionLocal e Base
├── depends.py      # Injeção de dependência de sessão do banco (get_db / db_dep)
├── models.py       # Entidades ORM (SQLAlchemy 2.x)
├── schema.py       # Contratos de entrada e saída (Pydantic V2)
└── main.py         # Entrypoint da aplicação, lifespan e registro dos routers
```