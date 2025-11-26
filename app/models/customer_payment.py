from sqlalchemy import Column, Integer, DateTime, ForeignKey, Numeric
from datetime import datetime, timezone
from app.core.database import Base


class CustomerPayment(Base):
    __tablename__ = "customer_payment"

    id = Column(Integer, primary_key=True, index=True)
    customer_invoice_id = Column(Integer, ForeignKey("customer_invoice.id"))
    amount = Column(Numeric(12, 2), nullable=False)
    paid_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))