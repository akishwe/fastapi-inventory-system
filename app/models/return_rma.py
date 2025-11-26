from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from app.core.database import Base
from sqlalchemy import func

class ReturnRMA(Base):
    __tablename__ = "returns"
    id = Column(Integer, primary_key=True, index=True)
    sales_order_item_id = Column(Integer, ForeignKey("sales_order_items.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    batch_id = Column(Integer, ForeignKey("product_batches.id"), nullable=True)
    quantity = Column(Float, nullable=False)
    reason = Column(String(255))
    status = Column(String(50), default="pending")  # pending, approved, rejected
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())