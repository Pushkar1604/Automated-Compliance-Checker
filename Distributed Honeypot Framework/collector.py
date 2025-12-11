#!/usr/bin/env python3
"""
Collector: a tiny FastAPI service to receive reports from agents.
Run:
  uvicorn collector:app --port 8000 --reload
Endpoints:
  POST /report  - accept JSON events
  GET /events   - list recent events
"""
from fastapi import FastAPI, Request
from collections import deque
import time

app = FastAPI()
EVENTS = deque(maxlen=10000)

@app.post("/report")
async def report(req: Request):
    j = await req.json()
    j["_received"] = time.time()
    EVENTS.appendleft(j)
    return {"status":"ok"}

@app.get("/events")
def get_events(limit: int=50):
    return list(EVENTS)[:limit]
