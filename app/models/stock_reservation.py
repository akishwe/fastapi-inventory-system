from sqlalchemy import Column, Integer, Float, ForeignKey, DateTime, String
from app.core.database import Base
from sqlalchemy import func

class StockReservation(Base):
    __tablename__ = "stock_reservations"
    id = Column(Integer, primary_key=True, index=True)
    stock_id = Column(Integer, ForeignKey("stocks.id"))
    sales_order_item_id = Column(Integer, ForeignKey("sales_order_items.id"), nullable=True)
    quantity = Column(Float, nullable=False)
    reserved_by = Column(String(255), nullable=True)
    expires_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())