from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from app.core.database import Base
from sqlalchemy import func


class SupplierPerformance(Base):
    __tablename__ = "supplier_performance"
    id = Column(Integer, primary_key=True, index=True)
    supplier_id = Column(Integer, ForeignKey("suppliers.id"))
    avg_lead_time_days = Column(Float)
    on_time_delivery_rate = Column(Float)
    quality_score = Column(Float)
    compliance_score = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())