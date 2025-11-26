from sqlalchemy import Column, Integer, DateTime, ForeignKey, String
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.core.database import Base


class Shipment(Base):
    __tablename__ = "shipment"

    id = Column(Integer, primary_key=True, index=True)
    sales_order_id = Column(Integer, ForeignKey("sales_order.id"))
    carrier_id = Column(Integer, ForeignKey("carrier.id"))
    shipped_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    delivered_at = Column(DateTime(timezone=True))
    status = Column(String(50), nullable=False)

    carrier = relationship("Carrier")
    sales_order = relationship("SalesOrder")
