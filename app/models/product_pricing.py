from sqlalchemy import Column, Integer, Float, String, ForeignKey
from app.core.database import Base
from sqlalchemy import func
from sqlalchemy.types import DateTime


class ProductPricing(Base):
    __tablename__ = "product_pricing"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    variant_id = Column(Integer, ForeignKey("product_variants.id"), nullable=True)
    price = Column(Float, nullable=False)
    currency = Column(String(10), default="USD")
    country = Column(String(100), nullable=True)
    start_date = Column(DateTime(timezone=True), server_default=func.now())
    end_date = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())