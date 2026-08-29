"""gateway — toy prod entrypoint, forwards to payments and auth. Port 8000.

GET  /health           -> {"status": "ok", "service": "gateway"}
GET  /metrics          -> {"requests_total": n, "errors_total": n, "latency_ms_last": ms}
POST /pay               -> forwarded to payments
POST /login             -> forwarded to auth
GET  /verify/{token}    -> forwarded to auth

Shared rules: one JSON log line per request to stdout:
{"ts", "service", "event", "path", "status"}
"""
from fastapi import FastAPI, HTTPException, status
import time

app=FastAPI()

@app.get("/health")
def get_health():
    return {"status":"ok"}

