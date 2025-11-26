from sqlalchemy import Column, Integer, DateTime, ForeignKey, Numeric
from datetime import datetime, timezone
from app.core.database import Base


class SupplierPayment(Base):
    __tablename__ = "supplier_payment"

    id = Column(Integer, primary_key=True, index=True)
    supplier_invoice_id = Column(Integer, ForeignKey("supplier_invoice.id"))
    amount = Column(Numeric(12, 2), nullable=False)
    paid_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))