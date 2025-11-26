from sqlalchemy import Column, Integer, String, ForeignKey, Float, DateTime, Boolean
from .base import Base
import datetime

class Returns(Base):
    __tablename__ = "returns"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    batch_id = Column(Integer, ForeignKey("product_batches.id"), nullable=True)
    quantity = Column(Float, nullable=False)
    return_type = Column(String(50))
    reason = Column(String(255))
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"))
    country = Column(String(100))
    currency = Column(String(10))
    language = Column(String(20))
    is_processed = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), default=datetime.datetime.utcnow)