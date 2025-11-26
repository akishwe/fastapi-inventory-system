from sqlalchemy import Column, Integer, DateTime, ForeignKey
from datetime import datetime, timezone
from app.core.database import Base

class ProductExpiry(Base):
    __tablename__ = "product_expiry"

    id = Column(Integer, primary_key=True, index=True)
    product_batch_id = Column(Integer, ForeignKey("product_batch.id"))
    expiry_date = Column(DateTime(timezone=True), nullable=False)