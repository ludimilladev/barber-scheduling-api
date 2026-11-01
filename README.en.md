[🇧🇷 Português](README.md) | 🇺🇸 English

# Barber API

REST API for barbershop appointment scheduling, built with **FastAPI**, **SQLAlchemy**, and **Pydantic**.
A study project focused on code organization, data validation, and automatic documentation.

## Project Status

Under development.

- [x] Barbers CRUD
- [x] Services CRUD
- [x] Clients CRUD, with phone number validation
- [ ] Appointments, with a rule to prevent scheduling conflicts
- [ ] Migration from SQLite to PostgreSQL
- [ ] Database migrations with Alembic
- [ ] Automated tests

## Technologies

- Python 3.10+
- [FastAPI](https://fastapi.tiangolo.com/): web framework and automatic documentation
- [SQLAlchemy 2.0](https://www.sqlalchemy.org/): ORM for database access
- [Pydantic v2](https://docs.pydantic.dev/): data validation and serialization
- [phonenumbers](https://github.com/daviddrysdale/python-phonenumbers) (via `pydantic-extra-types`): phone number validation and standardization
- SQLite (current) and PostgreSQL (planned)
- [Ruff](https://docs.astral.sh/ruff/) and [Black](https://black.readthedocs.io/): linting and formatting

## Project Structure

```
barber_api/
├── app/
│   ├── core/       # database configuration (engine and session)
│   ├── crud/       # functions that access the database
│   ├── models/     # tables (SQLAlchemy)
│   ├── routers/    # API endpoints
│   ├── schemas/    # data validation and format (Pydantic)
│   └── main.py     # application entry point
├── create_db.py    # creates the database tables
├── requirements.txt
└── README.md
```

Each layer has its own responsibility: the **router** receives the request, the **schema** validates the data,
the **crud** talks to the database, and the **model** describes the table.

## Running the Project

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/barber_api.git
cd barber_api

# 2. Create and activate the virtual environment
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Linux/macOS:
source .venv/bin/activate

# 3. Install the dependencies
pip install -r requirements.txt

# 4. Create the database tables
python create_db.py

# 5. Start the server
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## Interactive Documentation

With the server running, open:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

There you can see all the endpoints and test them directly in your browser.

<!-- Tip: add a screenshot of /docs here
![API documentation](docs/swagger.png)
-->

## Endpoints

All routes use the `/api/v1` prefix.

### Barbers

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/barbers` | List all barbers |
| GET | `/barbers/{id}` | Get a barber |
| POST | `/barbers` | Create a barber |
| PUT | `/barbers/{id}` | Replace all of a barber's data |
| PATCH | `/barbers/{id}` | Update only the fields sent |
| DELETE | `/barbers/{id}` | Delete a barber |

### Services

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/services` | List all services |
| GET | `/services/{id}` | Get a service |
| POST | `/services` | Create a service |
| PUT | `/services/{id}` | Replace all of a service's data |
| PATCH | `/services/{id}` | Update only the fields sent |
| DELETE | `/services/{id}` | Delete a service |

### Clients

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/clients` | List all clients |
| GET | `/clients/{id}` | Get a client |
| POST | `/clients` | Create a client |
| PUT | `/clients/{id}` | Replace all of a client's data |
| PATCH | `/clients/{id}` | Update only the fields sent |
| DELETE | `/clients/{id}` | Delete a client |

### Examples

Creating a service:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/services \
  -H "Content-Type: application/json" \
  -d '{"service_name": "Fade haircut", "price": "49.90", "duration_minutes": 30}'
```

Response (`201 Created`):

```json
{
  "id": 1,
  "service_name": "Fade haircut",
  "price": "49.90",
  "duration_minutes": 30
}
```

Creating a client (the phone number is standardized automatically):

```bash
curl -X POST http://127.0.0.1:8000/api/v1/clients \
  -H "Content-Type: application/json" \
  -d '{"client_name": "Ana Souza", "phone": "(21) 98765-4321"}'
```

Response (`201 Created`):

```json
{
  "id": 1,
  "client_name": "Ana Souza",
  "phone": "+5521987654321"
}
```

## Validation Rules

| Field | Rule |
|-------|------|
| `name` (barber) | text with 2 to 100 characters |
| `specialty` (barber) | text with 2 to 50 characters |
| `service_name` | text with 2 to 100 characters |
| `price` | greater than zero, up to 2 decimal places |
| `duration_minutes` | integer greater than zero |
| `client_name` | text with 2 to 100 characters |
| `phone` | valid phone number (Brazil by default), stored in international E.164 format (`+5521999999999`) |

Leading and trailing whitespace in text fields is removed automatically.

Response codes used: `200` (success), `201` (created), `204` (deleted),
`404` (not found), and `422` (invalid data).

## Next Steps

- Appointments table linking barber, client, service, and time slot
- Rule to prevent two appointments at the same time for the same barber
- Migration to PostgreSQL and use of Alembic
- Automated tests