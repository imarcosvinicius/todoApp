# TodoApp

API RESTful de Gerenciamento de Tarefas desenvolvida em **Python 3.13** com **FastAPI**, **SQLAlchemy** e **Pydantic V2**, gerenciada via **[uv](https://docs.astral.sh/uv/)**.

---

## 🛠️ Stack Tecnológica

- **Linguagem:** Python >= 3.13
- **Gerenciador de Pacotes e Ambiente:** [uv](https://github.com/astral-sh/uv)
- **Framework Web:** FastAPI (com `fastapi[standard]`, incluindo Uvicorn e FastAPI CLI)
- **ORM & Banco de Dados:** SQLAlchemy >= 2.1.6 com SQLite local
- **Validação e Serialização:** Pydantic V2

---

## 🚀 Como Executar

### Pré-requisitos
- [uv](https://docs.astral.sh/uv/getting-started/installation/) instalado.
- Python 3.13 (o `uv` gerencia e baixa a versão automaticamente se necessário).

### 1. Clonar o repositório
```bash
git clone <URL_DO_REPOSITORIO>
cd todoApp
```

### 2. Sincronizar o ambiente virtual e dependências
```bash
uv sync
```

### 3. Iniciar o servidor de desenvolvimento
```bash
uv run fastapi dev src/todoapp/main.py
```

A API estará em execução em `http://127.0.0.1:8000`.

### 📖 Documentação Interativa
Com o servidor rodando, você pode visualizar e testar todos os endpoints diretamente pelo navegador:
- **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 📌 Endpoints da API (CRUD de Tarefas)

A API possui um CRUD completo para gerenciamento de tarefas:

| Método | Rota | Descrição | Status Code |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Lista todas as tarefas | `200 OK` |
| `GET` | `/todo/{todo_id}` | Busca uma tarefa específica por ID | `200 OK` / `404 Not Found` |
| `POST` | `/todo` | Cadastra uma nova tarefa com validações | `201 Created` |
| `PUT` | `/todo/{todo_id}` | Atualiza todos os dados de uma tarefa existente | `204 No Content` / `404 Not Found` |
| `DELETE` | `/todo/{todo_id}` | Exclui uma tarefa existente | `204 No Content` / `404 Not Found` |

### Regras de Validação (`TodoRequest`):
- `title`: Obrigatório, mínimo de 3 caracteres.
- `description`: Obrigatório, entre 3 e 100 caracteres.
- `priority`: Obrigatório, número inteiro entre 1 e 5 (`gt=0, lt=6`).
- `complete`: Booleano (padrão: `false`).
- `todo_id`: Parâmetro de rota validado com `Path(gt=0)`.

---

## 📂 Estrutura Atual do Projeto

```text
src/todoapp/
├── database.py   # Configuração do SQLite, Engine e fábrica de sessões (SessionLocal)
├── depends.py    # Injeção de dependência get_db com ciclo de vida (yield/close) e db_dep
├── models.py     # Modelo ORM Todo mapeado para a tabela 'todos'
├── schema.py     # Schemas Pydantic V2 (TodoRequest e TodoResponse com from_attributes)
└── main.py       # Instância principal do FastAPI e definição das rotas do CRUD
```

---

## 🏛️ Arquitetura Alvo Recomendada (Próximos Passos)

Conforme a aplicação evoluir com autenticação e múltiplos domínios, a estrutura será expandida de forma modular:

```text
src/todoapp/
├── api/
│   ├── v1/
│   │   ├── endpoints/
│   │   │   ├── auth.py          # Autenticação e tokens JWT
│   │   │   ├── todos.py         # Endpoints CRUD de tarefas (/todos)
│   │   │   └── users.py         # Endpoints de cadastro e gestão de usuários
│   │   └── api.py               # Agrupador de rotas da versão 1
│   └── deps.py                  # Injeção de dependências (get_db, get_current_user)
├── core/
│   ├── config.py                # Configurações da aplicação e variáveis de ambiente
│   └── security.py              # Hashing de senhas e geração/validação de tokens JWT
├── db/
│   ├── base.py                  # Classe DeclarativeBase do SQLAlchemy 2.0
│   └── session.py               # Engine e SessionLocal (gerenciador de conexão get_db)
├── models/
│   ├── todo.py                  # Modelo ORM Todo
│   └── user.py                  # Modelo ORM User
├── schemas/
│   ├── todo.py                  # Schemas Pydantic de tarefas
│   └── user.py                  # Schemas Pydantic de usuários e tokens
└── main.py                      # Ponto de entrada do servidor ASGI e middlewares
```
