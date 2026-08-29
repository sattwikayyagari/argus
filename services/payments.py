"""payments — toy prod service, no dependencies. Port 8002.

GET  /health   -> {"status": "ok", "service": "payments"}
GET  /metrics  -> {"requests_total": n, "errors_total": n, "latency_ms_last": ms}
POST /pay      -> body {"order_id": str, "amount": int}
                  returns {"status": "paid", "order_id": ...}

Shared rules: one JSON log line per request to stdout:
{"ts", "service", "event", "path", "status"}
"""
from fastapi import FastAPI, HTTPException, status, Request
import time
from pydantic import BaseModel
from datetime import datetime, timezone
import json

app=FastAPI()

metrics= {"requests_total":0,"errors_total":0,"latency_ms_last":0}

class PaymentRequest(BaseModel):
    order_id: str
    amount: int

@app.middleware("http")
async def observe_metrics(request: Request, call_next):
    start_latency=time.perf_counter()
    response= await call_next(request)
    metrics["requests_total"]+=1
    if response.status_code>=400:
        metrics["errors_total"]+=1
    metrics["latency_ms_last"]=round((time.perf_counter()-start_latency)*1000,2)
    print(json.dumps({"ts":datetime.now(timezone.utc).isoformat(),"service":"payments","event":"request","path": request.url.path,"status":response.status_code}),flush=True)
    return response


@app.get("/health")
def get_health():
    return {"status":"ok","service":"payments"}

@app.get("/metrics")
def get_metrics():
    return metrics

@app.post("/pay")
def post_payments(payment: PaymentRequest):
    order_id=payment.order_id
    amount= payment.amount
    if amount<0:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail="Amount cannot be negative")
    else:
        return {"status": "paid", "order_id": order_id}