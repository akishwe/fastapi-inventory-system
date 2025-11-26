from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from app.core.database import Base
from sqlalchemy import func


class SalesOrder(Base):
    __tablename__ = "sales_orders"
    id = Column(Integer, primary_key=True, index=True)
    so_number = Column(String(100), unique=True, nullable=False)
    customer_name = Column(String(255))
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"))
    total_amount = Column(Float, nullable=False)
    currency = Column(String(10))
    country = Column(String(100))
    status = Column(String(50), default="pending")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())