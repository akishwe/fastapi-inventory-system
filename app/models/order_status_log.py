from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from app.core.database import Base
from sqlalchemy import func


class OrderStatusLog(Base):
    __tablename__ = "order_status_logs"
    id = Column(Integer, primary_key=True, index=True)
    order_type = Column(String(20))  # 'purchase' or 'sales'
    order_id = Column(Integer)
    previous_status = Column(String(50))
    new_status = Column(String(50))
    changed_by = Column(String(255))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
