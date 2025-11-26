from sqlalchemy import Column, String, Integer, Boolean, Float, DateTime
from app.core.database import Base
from datetime import timezone, datetime


class Warehouse(Base):
    __tablename__ = "warehouses"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, unique=True)
    location = Column(String(255))
    country = Column(String(100))
    capacity = Column(Float)
    currency = Column(String(10))
    time_zone = Column(String(50))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), default=datetime.datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)