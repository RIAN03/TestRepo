from fastapi import FastAPI, HTTPException
from services import calculate_order_summary

app = FastAPI(title="Order Service")


@app.post("/orders")
def create_order(payload: dict):
    try:
        summary = calculate_order_summary(payload)
        return {"status": "created", "order": summary}
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
