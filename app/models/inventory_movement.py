from sqlalchemy import Column, Integer, String, ForeignKey, Float, DateTime
from .base import Base
import datetime

class InventoryMovement(Base):
    __tablename__ = "inventory_movements"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    from_warehouse_id = Column(Integer, ForeignKey("warehouses.id"), nullable=True)
    to_warehouse_id = Column(Integer, ForeignKey("warehouses.id"), nullable=True)
    batch_id = Column(Integer, ForeignKey("product_batches.id"), nullable=True)
    movement_type = Column(String(50))
    quantity = Column(Float, nullable=False)
    reference = Column(String(255))
    country = Column(String(100))
    currency = Column(String(10))
    created_at = Column(DateTime(timezone=True))