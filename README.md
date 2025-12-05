# MTGO Decklists Service (stub)

A new service to ingest MTGO decklists continuously and expose them via a small REST API. This repo
starts with a scaffold (FastAPI + Docker) and planning docs; scraping and ingestion logic from the
desktop app will be ported here next.

## Goals
- Continuously crawl MTGO decklists, normalize payloads, and store events/decks in a database.
- Serve low-latency read APIs for events, decks, and archetype summaries.
- Run as a containerized service; prioritize availability and consistency for read-mostly traffic.

## Stack (initial)
- Python 3.11+, FastAPI, Uvicorn.
- Postgres for durable storage (SQLite acceptable for dev).
- Dockerized entrypoint; deploy to a managed container host.

## Quick start
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .
uvicorn app.main:app --reload
```

## Status
- API surface stubbed (`/healthz`, placeholder deck/event routes).
- Capacity and architecture notes in `docs/`.
- Scraping/ingestion still to be ported from the desktop app.
