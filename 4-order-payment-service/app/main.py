import os
import uuid
from datetime import datetime, timezone
from typing import List
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="Order & Payment Service",
    version="1.0.0",
    description="Checkout and order history microservice on port 8003.",
)


class OrderLineItem(BaseModel):
    product_id: str
    name: str
    price: float = Field(gt=0)
    quantity: int = Field(ge=1)


class CreateOrderRequest(BaseModel):
    items: List[OrderLineItem]
    total_amount: float = Field(gt=0)


ORDERS: List[dict] = []


def db_configured() -> bool:
    return bool(os.getenv("DB_PASSWORD", "").strip())


def persistence_mode() -> str:
    if os.getenv("RDS_ENDPOINT", "").strip() and db_configured():
        return "rds-postgresql"
    return "in-memory-lab"


@app.get("/health")
def health():
    return {"status": "healthy", "service": "4-order-payment-service", "port": 8003}


@app.get("/ready")
def ready():
    return {
        "status": "ready",
        "service": "4-order-payment-service",
        "db_password_injected": db_configured(),
        "persistence_mode": persistence_mode(),
    }


@app.get("/api/orders")
def list_orders():
    return {
        "service": "4-order-payment-service",
        "persistence_mode": persistence_mode(),
        "db_password_injected": db_configured(),
        "orders": list(reversed(ORDERS)),
    }


@app.post("/api/orders")
def create_order(payload: CreateOrderRequest):
    order = {
        "order_id": f"ORD-{uuid.uuid4().hex[:6].upper()}",
        "items": [item.model_dump() for item in payload.items],
        "total_amount": round(payload.total_amount, 2),
        "status": "PAID",
        "persistence_mode": persistence_mode(),
        "created_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    ORDERS.append(order)
    return order
