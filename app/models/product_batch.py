from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Float, Boolean
from sqlalchemy.orm import relationship
from .base import Base
import datetime

class ProductBatch(Base):
    __tablename__ = "product_batches"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    batch_no = Column(String(100), nullable=False)
    manufacture_date = Column(DateTime(timezone=True))
    expiry_date = Column(DateTime(timezone=True))
    quantity = Column(Float, nullable=False)
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"))
    country = Column(String(100))
    currency = Column(String(10))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), default=datetime.datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)
    product = relationship("Product", back_populates="batches")