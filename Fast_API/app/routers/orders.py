from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from ..schemas import Order
from ..storage import get_all_orders, get_order, create_order

router = APIRouter()

@router.get("/")
def read_orders():
    data = get_all_orders()
    return {"orders": data, "total": len(data)}

@router.get("/{order_id}")
def read_order(order_id: int):
    order = get_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"order": order}

@router.post("/")
def create(order: Order):
    oid, o = create_order(order)
    return {"message": "Order created", "order_id": oid, "order": o}
