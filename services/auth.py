"""auth — toy prod service, depends on redis (tokens). Port 8001.

GET  /health           -> {"status": "ok", "service": "auth"}
GET  /metrics          -> {"requests_total": n, "errors_total": n, "latency_ms_last": ms}
POST /login            -> body {"username": str, "password": str}
                          stores a token in redis (TTL your call), returns it
GET  /verify/{token}   -> reads redis; valid vs invalid/expired response is your call

Shared rules: one JSON log line per request to stdout:
{"ts", "service", "event", "path", "status"}

Open decision (D2): what auth's /health means when redis is down —
your stance was "depends who's asking". Resolve it in code.
"""
