# Back-of-the-envelope capacity

Assumptions for ~1,000 users of the desktop app hitting this API:

- Active users/day: 200–400 (conservative peak). Requests/user/day: 20 (archetypes, deck lookups).
- Total requests/day: ~8k (low) to ~20k (high). Peak rate: ~15–30 req/minute. Easily handled by a
  single small container instance.
- Response sizes: mostly JSON/text. Deck text ~5–10 KB; event payloads 50–150 KB. Bandwidth at peak:
  << 1 MB/s.
- Data volume: assume 100k decks retained. Deck payload (JSON + text + metadata) ~5 KB average →
  ~500 MB raw; under 2–3 GB including indexes. Postgres fits comfortably on small storage.
- Latency target: sub-200 ms p95 from API (local region). Use Postgres + simple queries + indexes on
  deck_id, event_id, publish_date, format, archetype.

Implications:
- One web container (FastAPI+Uvicorn) with 2–4 workers is enough; autoscale not required initially.
- Postgres prioritized for availability + consistency; add read replicas later if needed.
- Redis optional for response caching/rate limiting; not required at this scale.
- Daily/weekly ingestion schedules are fine; ingestion can be single-worker with polite delays.
