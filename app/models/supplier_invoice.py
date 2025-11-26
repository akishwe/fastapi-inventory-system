from sqlalchemy import Column, Integer, DateTime, ForeignKey, Numeric, String
from datetime import datetime, timezone
from app.core.database import Base

class SupplierInvoice(Base):
    __tablename__ = "supplier_invoice"

    id = Column(Integer, primary_key=True, index=True)
    supplier_id = Column(Integer, ForeignKey("supplier.id"))
    purchase_order_id = Column(Integer, ForeignKey("purchase_order.id"))
    invoice_number = Column(String(120), nullable=False)
    amount = Column(Numeric(12, 2), nullable=False)
    issued_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    due_at = Column(DateTime(timezone=True))
    status = Column(String(50), nullable=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))