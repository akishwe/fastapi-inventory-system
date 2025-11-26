from sqlalchemy import Column, Integer, Float, ForeignKey, DateTime, String
from app.core.database import Base
from sqlalchemy import func


class Stock(Base):
    __tablename__ = "stocks"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    batch_id = Column(Integer, ForeignKey("product_batches.id"), nullable=True)
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"))
    quantity = Column(Float, nullable=False)
    reserved_quantity = Column(Float, default=0)
    available_quantity = Column(Float, default=0)
    currency = Column(String(10))
    country = Column(String(100))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())