
# MarketingBoost (Backend MVP)

A FastAPI backend for **MarketingBoost**: lead ingestion (ToS-safe), scoring & tiering, script generation (SMS/call), contact outcomes, and suppression to avoid re-contacting the same lead. Defaults to **SQLite** so you can run in minutes; works with Postgres by switching `DATABASE_URL`.

## Quick Start (Dev)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
# optional: seed demo leads
python seed.py
```

Open Swagger: `http://127.0.0.1:8000/docs`

## Endpoints
- POST `/api/v1/leads/ingest`
- GET  `/api/v1/leads`
- POST `/api/v1/leads/{id}/contact`
- POST `/api/v1/leads/{id}/status`
- GET  `/api/v1/leads/{id}/scripts`
- POST `/api/v1/rank`

## Notes
- Ingestion via email alerts/manual/extension (ToS-safe).
- Ranking in `app/scoring.py`.
- Suppression uses hash of `(source, source_post_id or url)`.
- Timezone rendering via query param `?tz=America/Phoenix`.
