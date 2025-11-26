from sqlalchemy import Column, String, Integer, Float, Boolean, ForeignKey, Text, DateTime
from sqlalchemy.orm import relationship
from app.core.database import Base
from datetime import timezone, datetime


class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    sku = Column(String(100), unique=True, nullable=False)
    description = Column(Text)
    barcode = Column(String(100), unique=True)
    category_id = Column(Integer, ForeignKey("categories.id"))
    cost_price = Column(Float, nullable=False)
    sale_price = Column(Float, nullable=False)
    currency = Column(String(10))
    country_of_origin = Column(String(100))
    language = Column(String(20))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    batches = relationship("ProductBatch", back_populates="product")