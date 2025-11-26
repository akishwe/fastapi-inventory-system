from sqlalchemy import Column, Integer, DateTime, String, ForeignKey
from datetime import datetime, timezone
from app.core.database import Base


class TrackingEvent(Base):
    __tablename__ = "tracking_event"

    id = Column(Integer, primary_key=True, index=True)
    shipment_id = Column(Integer, ForeignKey("shipment.id"))
    status = Column(String(120), nullable=False)
    location = Column(String(255))
    event_time = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))