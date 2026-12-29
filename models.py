from pydantic import BaseModel, model_validator
from typing import List


class OrderItem(BaseModel):
    product_id: str
    name: str
    price: float
    quantity: int

    @model_validator(mode='after')
    def quantity_must_be_positive(self) -> 'OrderItem':
        if self.quantity <= 0:
            raise ValueError("Quantity must be greater than zero")
        return self

    class Config:
        orm_mode = True


class OrderRequest(BaseModel):
    customer_email: str
    items: List[OrderItem]
    coupon_code: str | None = None
