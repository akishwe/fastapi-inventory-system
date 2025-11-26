from sqlalchemy import Column, String, Integer, Boolean, ForeignKey, DateTime
from app.core.database import Base
from datetime import timezone, datetime


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    phone = Column(String(50))
    mobile_code = Column(String(10))
    password = Column(String(255), nullable=False)
    role = Column(String(50), nullable=False)
    country = Column(String(100))
    currency = Column(String(10))
    language = Column(String(20))
    timezone = Column(String(50))
    address = Column(String(500))
    preferred_warehouse_id = Column(Integer, ForeignKey("warehouses.id"), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))