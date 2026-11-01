🇧🇷 Português | [🇺🇸 English](README.en.md)
# Barber API

API REST para agendamento em barbearias, construída com **FastAPI**, **SQLAlchemy** e **Pydantic**.
Projeto de estudo com foco em organização de código, validação de dados e documentação automática.

## Status do projeto

Em desenvolvimento.

- [x] CRUD de barbeiros
- [x] CRUD de serviços
- [x] CRUD de clientes, com validação de telefone
- [ ] Agendamentos (appointments), com regra para evitar conflito de horário
- [ ] Migração do SQLite para PostgreSQL
- [ ] Migrações de banco com Alembic
- [ ] Testes automatizados

## Tecnologias

- Python 3.10+
- [FastAPI](https://fastapi.tiangolo.com/): framework web e documentação automática
- [SQLAlchemy 2.0](https://www.sqlalchemy.org/): ORM para acesso ao banco
- [Pydantic v2](https://docs.pydantic.dev/): validação e serialização dos dados
- [phonenumbers](https://github.com/daviddrysdale/python-phonenumbers) (via `pydantic-extra-types`): validação e padronização de telefones
- SQLite (atual) e PostgreSQL (planejado)
- [Ruff](https://docs.astral.sh/ruff/) e [Black](https://black.readthedocs.io/): lint e formatação

## Estrutura do projeto

```
barber_api/
├── app/
│   ├── core/       # configuração do banco (engine e sessão)
│   ├── crud/       # funções que acessam o banco
│   ├── models/     # tabelas (SQLAlchemy)
│   ├── routers/    # endpoints da API
│   ├── schemas/    # validação e formato dos dados (Pydantic)
│   └── main.py     # ponto de entrada da aplicação
├── create_db.py    # cria as tabelas no banco
├── requirements.txt
└── README.md
```

Cada camada tem uma responsabilidade: o **router** recebe a requisição, o **schema** valida os dados,
o **crud** conversa com o banco e o **model** descreve a tabela.

## Como rodar

```bash
# 1. Clonar o repositório
git clone https://github.com/<seu-usuario>/barber_api.git
cd barber_api

# 2. Criar e ativar o ambiente virtual
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Linux/macOS:
source .venv/bin/activate

# 3. Instalar as dependências
pip install -r requirements.txt

# 4. Criar as tabelas no banco
python create_db.py

# 5. Iniciar o servidor
uvicorn app.main:app --reload
```

A API fica disponível em `http://127.0.0.1:8000`.

## Documentação interativa

Com o servidor rodando, abra:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

Nela é possível ver todos os endpoints e testá-los direto pelo navegador.

<!-- Dica: adicione um print do /docs aqui
![Documentação da API](docs/swagger.png)
-->

## Endpoints

Todas as rotas usam o prefixo `/api/v1`.

### Barbeiros

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/barbers` | Lista todos os barbeiros |
| GET | `/barbers/{id}` | Busca um barbeiro |
| POST | `/barbers` | Cria um barbeiro |
| PUT | `/barbers/{id}` | Substitui todos os dados do barbeiro |
| PATCH | `/barbers/{id}` | Atualiza apenas os campos enviados |
| DELETE | `/barbers/{id}` | Remove um barbeiro |

### Serviços

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/services` | Lista todos os serviços |
| GET | `/services/{id}` | Busca um serviço |
| POST | `/services` | Cria um serviço |
| PUT | `/services/{id}` | Substitui todos os dados do serviço |
| PATCH | `/services/{id}` | Atualiza apenas os campos enviados |
| DELETE | `/services/{id}` | Remove um serviço |

### Clientes

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/clients` | Lista todos os clientes |
| GET | `/clients/{id}` | Busca um cliente |
| POST | `/clients` | Cria um cliente |
| PUT | `/clients/{id}` | Substitui todos os dados do cliente |
| PATCH | `/clients/{id}` | Atualiza apenas os campos enviados |
| DELETE | `/clients/{id}` | Remove um cliente |

### Exemplos

Criando um serviço:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/services \
  -H "Content-Type: application/json" \
  -d '{"service_name": "Corte degradê", "price": "49.90", "duration_minutes": 30}'
```

Resposta (`201 Created`):

```json
{
  "id": 1,
  "service_name": "Corte degradê",
  "price": "49.90",
  "duration_minutes": 30
}
```

Criando um cliente (o telefone é padronizado automaticamente):

```bash
curl -X POST http://127.0.0.1:8000/api/v1/clients \
  -H "Content-Type: application/json" \
  -d '{"client_name": "Ana Souza", "phone": "(21) 98765-4321"}'
```

Resposta (`201 Created`):

```json
{
  "id": 1,
  "client_name": "Ana Souza",
  "phone": "+5521987654321"
}
```

## Regras de validação

| Campo | Regra |
|-------|-------|
| `name` (barbeiro) | texto de 2 a 100 caracteres |
| `specialty` (barbeiro) | texto de 2 a 50 caracteres |
| `service_name` | texto de 2 a 100 caracteres |
| `price` | maior que zero, até 2 casas decimais |
| `duration_minutes` | inteiro maior que zero |
| `client_name` | texto de 2 a 100 caracteres |
| `phone` | número de telefone válido (Brasil por padrão), salvo no formato internacional E.164 (`+5521999999999`) |

Espaços no início e no fim dos textos são removidos automaticamente.

Códigos de resposta usados: `200` (sucesso), `201` (criado), `204` (removido),
`404` (não encontrado) e `422` (dados inválidos).

## Próximos passos

- Tabela de agendamentos ligando barbeiro, cliente, serviço e horário
- Regra para impedir dois agendamentos no mesmo horário para o mesmo barbeiro
- Migração para PostgreSQL e uso do Alembic
- Testes automatizados