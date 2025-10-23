from typing import Dict, Any, Optional
from .schemas import Order

_orders: Dict[int, Dict[str, Any]] = {}
_order_counter = 1


def get_all_orders() -> Dict[int, Dict[str, Any]]:
    """Return a dictionary of all orders keyed by id."""
    return _orders


def get_order(order_id: int) -> Optional[Dict[str, Any]]:
    return _orders.get(order_id)


def create_order(order: Order) -> (int, Dict[str, Any]):
    global _order_counter
    oid = _order_counter
    _orders[oid] = order.dict()
    _order_counter += 1
    return oid, _orders[oid]
