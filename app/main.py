from __future__ import annotations

from datetime import datetime

from fastapi import FastAPI

app = FastAPI(title="MTGO Decklists Service", version="0.0.1")


@app.get("/healthz")
def healthz() -> dict[str, str]:
    """Readiness/liveness endpoint."""
    return {"status": "ok", "timestamp": datetime.utcnow().isoformat() + "Z"}


@app.get("/events")
def list_events() -> dict[str, str]:
    """Placeholder for MTGO events listing."""
    return {"message": "events endpoint stub"}


@app.get("/decks/{deck_id}")
def get_deck(deck_id: str) -> dict[str, str]:
    """Placeholder for deck retrieval."""
    return {"deck_id": deck_id, "message": "deck endpoint stub"}
