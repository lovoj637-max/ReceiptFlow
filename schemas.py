from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
  email: EmailStr
  password: str


class UserResponse(BaseModel):
  id: int
  email: str
  created_at: datetime

  class Config:
    from_attributes = True


class DocumentResponse(BaseModel):
  id: int
  filename: str
  total_amount: Optional[float] = None
  invoice_date: Optional[str] = None
  created_at: Optional[datetime] = None

  class Config:
    from_attributes = True