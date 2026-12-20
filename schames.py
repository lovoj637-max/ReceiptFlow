from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field, FiniteFloat


EXPENSE_CATEGORIES = (
  "Uncategorized",
  "Advertising",
  "Car and travel",
  "Contractors",
  "Insurance",
  "Meals",
  "Office supplies",
  "Professional services",
  "Rent",
  "Software",
  "Supplies",
  "Utilities",
  "Other",
)


class UserCreate(BaseModel):
  email: EmailStr
  password: str


class EmailVerificationRequest(BaseModel):
  email: EmailStr


class UserResponse(BaseModel):
  id: int
  email: str
  created_at: datetime

  class Config:
    from_attributes = True


class PaymentMethodCreate(BaseModel):
  brand: str
  last4: str
  expiry_month: int
  expiry_year: int
  card_holder_name: str
  billing_zip: Optional[str] = None
  is_default: bool = False


class StripePriceCreate(BaseModel):
  amount: float = Field(default=5.0, gt=0, description="Amount in major currency units")
  currency: str = Field(default="usd", min_length=3, max_length=3)
  interval: str = Field(default="month", pattern="^(day|week|month|year)$")
  product_id: Optional[str] = None


class PaymentMethodResponse(BaseModel):
  id: int
  brand: str
  last4: str
  expiry_month: int
  expiry_year: int
  card_holder_name: str
  billing_zip: Optional[str] = None
  is_default: bool
  created_at: Optional[datetime] = None

  class Config:
    from_attributes = True


class DocumentResponse(BaseModel):
  id: int
  filename: str
  merchant: Optional[str] = None
  total_amount: Optional[float] = None
  invoice_date: Optional[str] = None
  raw_text: Optional[str] = None
  expense_category: str = "Uncategorized"
  business_purpose: Optional[str] = None
  created_at: Optional[datetime] = None

  class Config:
    from_attributes = True


class DocumentUpdate(BaseModel):
  merchant: Optional[str] = Field(default=None, max_length=255)
  invoice_date: Optional[str] = Field(default=None, max_length=50)
  expense_category: Optional[str] = Field(default=None, max_length=64)
  business_purpose: Optional[str] = Field(default=None, max_length=1000)


class ExpenseCreate(BaseModel):
  merchant: str = Field(min_length=1, max_length=255)
  amount: FiniteFloat = Field(gt=0)
  expense_date: date
  expense_category: str = Field(default="Uncategorized", max_length=64)
  business_purpose: Optional[str] = Field(default=None, max_length=1000)


class ExpenseUpdate(BaseModel):
  merchant: Optional[str] = Field(default=None, max_length=255)
  amount: Optional[FiniteFloat] = Field(default=None, gt=0)
  expense_date: Optional[date] = None
  expense_category: Optional[str] = Field(default=None, max_length=64)
  business_purpose: Optional[str] = Field(default=None, max_length=1000)


class ExpenseResponse(BaseModel):
  id: int
  merchant: str
  amount: float
  expense_date: date
  expense_category: str
  business_purpose: Optional[str] = None
  created_at: Optional[datetime] = None

  class Config:
    from_attributes = True