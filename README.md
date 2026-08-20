# FullStack Farm

FastAPI backend for managing farm players. It exposes a REST API backed by MongoDB and is configured to work with a frontend running at `http://localhost:3000`.

## Stack

- [FastAPI](https://fastapi.tiangolo.com/)
- [Pydantic](https://docs.pydantic.dev/) for request models
- [PyMongo](https://pymongo.readthedocs.io/) for MongoDB
- [Uvicorn](https://www.uvicorn.org/) as the ASGI server

## Project structure

```
farm1/
├── api.py                 # App entry point, CORS, router registration
├── config/
│   └── database.py        # MongoDB client
├── models/
│   └── player.py          # Player request model
├── routes/
│   └── player.py          # Player CRUD endpoints
└── schemas/
    └── player.py          # MongoDB document → API response mapping
```

## Prerequisites

- Python 3.10+
- MongoDB running locally (default: `localhost:27017`)

The API uses the `local` database and the `player` collection.

## Setup

```bash
cd farm1
python -m venv .venv
```

Activate the virtual environment:

- Windows (PowerShell): `.venv\Scripts\Activate.ps1`
- macOS / Linux: `source .venv/bin/activate`

Install dependencies:

```bash
pip install fastapi uvicorn pymongo pydantic
```

## Run

From the `farm1` directory:

```bash
uvicorn api:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive docs:

- Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- ReDoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## API

| Method | Path | Description |
| ------ | ---- | ----------- |
| `GET` | `/` | Welcome message |
| `GET` | `/players` | List all players |
| `GET` | `/players/{player_id}` | Get a player by ID |
| `POST` | `/players` | Create a player |
| `PUT` | `/players/{player_id}` | Update a player |
| `DELETE` | `/players/{player_id}` | Delete a player |

### Player payload

```json
{
  "player_name": "Alex",
  "player_age": 24,
  "player_team": "North Barn"
}
```

Responses use a flattened shape:

```json
{
  "id": "66f1c2a3b4d5e6f789012345",
  "name": "Alex",
  "age": 24,
  "team": "North Barn"
}
```

### Examples

Create a player:

```bash
curl -X POST http://127.0.0.1:8000/players \
  -H "Content-Type: application/json" \
  -d "{\"player_name\": \"Alex\", \"player_age\": 24, \"player_team\": \"North Barn\"}"
```

List players:

```bash
curl http://127.0.0.1:8000/players
```

## CORS

Requests from `http://localhost:3000` are allowed so a local frontend can call the API during development.
