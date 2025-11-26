from sqlalchemy import Column, Integer, String, ForeignKey, Float, DateTime
from app.core.database import Base
import datetime


class StockLedger(Base):
    __tablename__ = "stock_ledger"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"))
    batch_id = Column(Integer, ForeignKey("product_batches.id"), nullable=True)
    movement_type = Column(String(50))
    quantity = Column(Float, nullable=False)
    valuation_rate = Column(Float)
    currency = Column(String(10))
    reference = Column(String(255))
    country = Column(String(100))
    created_at = Column(DateTime(timezone=True), default=datetime.datetime.utcnow)