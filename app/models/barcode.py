from sqlalchemy import Column, Integer, String, ForeignKey, Boolean, DateTime
from app.core.database import Base
import datetime


class Barcode(Base):
    __tablename__ = "barcodes"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    batch_id = Column(Integer, ForeignKey("product_batches.id"), nullable=True)
    code = Column(String(100), unique=True, nullable=False)
    type = Column(String(50))
    country = Column(String(100))
    currency = Column(String(10))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), default=datetime.datetime.utcnow)