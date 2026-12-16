from pydantic import BaseModel, validator
from typing import List


class OrderItem(BaseModel):
    product_id: str
    name: str
    price: float
    quantity: int

    @validator("quantity")
    def quantity_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError("Quantity must be greater than zero")
        return v

    class Config:
        orm_mode = True


class OrderRequest(BaseModel):
    customer_email: str
    items: List[OrderItem]
    coupon_code: str | None = None
