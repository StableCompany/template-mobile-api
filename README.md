# Mobile API Template

FastAPI backend for mobile applications, with PostgreSQL. The mobile app itself lives in app stores; this provides the backend API.

## Local Development

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export DATABASE_URL=postgresql://postgres:postgres@localhost:5432/mydb
uvicorn app.main:app --reload
```

## Endpoints

- `GET /health` — health check
- `GET /api/items` — list items
- `POST /api/items` — create item (`{"name": "..."}`)

## Environment Variables

| Variable       | Default | Description |
|----------------|---------|-------------|
| `PORT`         | `8000`  | Server port (set by Railway) |
| `DATABASE_URL` | —       | PostgreSQL connection string (set by Railway) |
