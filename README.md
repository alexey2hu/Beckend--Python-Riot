# Riot Backend API

Backend service for League of Legends analytics built with FastAPI, PostgreSQL, SQLAlchemy Async, and Riot Games API.

---

# Features

* Sync League of Legends player data
* Store match history in PostgreSQL
* Retrieve recent matches
* Champion statistics aggregation
* Async architecture
* Dockerized environment
* Alembic migrations
* Swagger/OpenAPI documentation

---

# Tech Stack

* Python 3.12
* FastAPI
* PostgreSQL
* SQLAlchemy Async
* Alembic
* AsyncPG
* Docker
* Riot Games API

---

# Project Structure

```text
app/
├── api/
│   └── routes/
├── core/
├── db/
├── models/
├── repositories/
├── schemas/
├── services/
├── clients/
└── main.py

alembic/
alembic.ini
requirements.txt
backend_test.md
Dockerfile
docker-compose.yml
README.md
.env.example
.gitignore
.dockerignore
```

---

# API Endpoints

## Players

### Sync player and matches

```http
POST /players/sync
```

Request body:

```json
{
  "game_name": "Nickname",
  "tag_line": "EUW"
}
```

---

## Match History

### Get recent matches by player PUUID

```http
GET /players/{puuid}/matches
```

Example response:

```json
[
  {
    "match_id": "EUW1_123456789",
    "champion_name": "Ahri",
    "kills": 10,
    "deaths": 2,
    "assists": 8,
    "win": true,
    "queue_id": 420,
    "patch": "15.10"
  }
]
```

---

## Champion Statistics

### Get champion stats for player

```http
GET /players/{puuid}/stats/champions
```

Example response:

```json
[
  {
    "champion_name": "Ahri",
    "games": 12,
    "wins": 8,
    "winrate": 66.67,
    "kda": 4.2
  }
]
```

---

## Healthcheck

```http
GET /healthz
```

---

# Environment Variables

Create `.env` file from `.env.example`.

Example:

```env
DATABASE_URL=postgresql+asyncpg://postgres:postgres@db:5432/riot_db
SYNC_DATABASE_URL=postgresql://postgres:postgres@db:5432/riot_db

RIOT_API_KEY=YOUR_RIOT_API_KEY
```

---

# Run with Docker

## Build and start

```bash
docker compose up --build
```

---

## Stop containers

```bash
docker compose down -v
```

---

# Swagger Documentation

After запуск:

```text
http://localhost:8000/docs
```

---

# Database Migrations

Create migration:

```bash
alembic revision --autogenerate -m "migration name"
```

Apply migrations:

```bash
alembic upgrade head
```

---

# Local Development

Install dependencies:

```bash
pip install -r requirements.txt
```

Run server locally:

```bash
uvicorn app.main:app --reload
```

---

# Notes

* PostgreSQL runs inside Docker container
* Alembic migrations run automatically on container startup
* Riot API key is required
* Async SQLAlchemy is used for database access

---

# Author

Alexey(https://github.com/alexey2hu)