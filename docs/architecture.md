# Architecture outline

## Principles
- Run as a containerized, read-heavy service. Prioritize availability and consistency; low-latency
  responses for mostly-text payloads.
- Centralize MTGO scraping/ingestion so desktop clients only call a REST API.
- Keep ingestion resilient: retries/backoff, caching, and observability (structured logs/metrics).

## High-level components
- **API (FastAPI)**: read-only endpoints for events, decks, archetypes, and text exports.
- **Scraper**: ported from the desktop app (`navigators/mtgo_decklists.py`) with polite defaults
  (timeouts, user-agent, small concurrency).
- **Ingestion worker**: scheduled job (APScheduler/Celery/cron) to crawl index pages, fetch event
  payloads, normalize decks, classify archetypes, and persist to the DB.
- **Classifier**: bundle the archetype classifier here so archetype assignment happens server-side.
- **Storage**: Postgres as the primary store (SQLite for local dev). Schema for events, decks, card
  entries (main/side), archetypes, and refresh snapshots. Alembic for migrations.
- **Cache**: optional Redis for request caching or ingestion rate limiting.
- **Client SDK**: thin typed client for consumers (desktop app + scripts).

## API sketch
- `GET /healthz`
- `GET /events?format=modern&start=YYYY-MM-DD&end=YYYY-MM-DD&limit=50`
- `GET /events/{event_id}/decks`
- `GET /decks?archetype=Yawgmoth&format=modern&limit=50`
- `GET /decks/{deck_id}` and `GET /decks/{deck_id}/text`
- `GET /archetypes?format=modern`
- Responses include stable ids, publish dates, `source=mtgo`, cache timestamps, and ETags where
  practical.

## Deployment
- Containerized (Dockerfile + compose). One web container + one worker container; Postgres managed
  or in compose for dev.
- Small footprint; a single small VM/container instance should handle expected load.
- Logging to stdout; health endpoints for probes; room for Prometheus/OpenTelemetry hooks later.
