from datetime import datetime
from typing import Optional
from pydantic import BaseModel, HttpUrl


class PriceLogResponse(BaseModel):
    id: int
    price: float
    scraped_at: datetime

    class Config:
        from_attributes = True


class ProductCreate(BaseModel):
    title: str
    url: str
    target_price: Optional[float] = None


class ProductResponse(BaseModel):
    id: int
    title: str
    url: str
    target_price: Optional[float]
    created_at: datetime
    price_logs: list[PriceLogResponse] = []

    class Config:
        from_attributes = True