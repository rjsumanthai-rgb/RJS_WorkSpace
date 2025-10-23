from pydantic import BaseModel
from typing import Optional

class Order(BaseModel):
    customer_name: str
    product: str
    quantity: int
    price: float
    status: Optional[str] = "pending"
