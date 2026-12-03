from datetime import datetime
from typing import Optional
from sqlalchemy import DateTime, Float, ForeignKey, String, Text, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from database import Base
from sqlalchemy import Column, Float, Integer, String
from database import Base
from sqlalchemy import Column, DateTime, Float, Integer, String, Text, func


class Document(Base):
  __tablename__ = "users"

  id = Column(Integer, primary_key=True, index=True)
  filename = Column(String(255), nullable=False)
  file_path = Column(String(500), nullable=False)
  total_amount = Column(Float, nullable=True)
  invoice_date = Column(String(50), nullable=True)
  raw_text = Column(Text, nullable=True)
  created_at = Column(DateTime(timezone=True), server_default=func.now())

class Base(DeclarativeBase):
  pass


class Document(Base):
  __tablename__ = "documents"

  id: Mapped[int] = mapped_column(primary_key=True, index=True)
  user_id: Mapped[int] = mapped_column(
      ForeignKey("users.id", ondelete="CASCADE"), nullable=False
  )

  filename: Mapped[str] = mapped_column(String(255), nullable=False)
  file_path: Mapped[str] = mapped_column(String(500), nullable=False)
  status: Mapped[str] = mapped_column(
      String(50), default="pending"
  )  # pending, processed, failed

  # Extracted Fields
  vendor_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
  total_amount: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
  invoice_date: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
  raw_text: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

  created_at: Mapped[datetime] = mapped_column(
      DateTime(timezone=True), server_default=func.now()
  )