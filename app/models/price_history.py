from sqlalchemy import Column, Integer, Float, ForeignKey, DateTime, String
from app.core.database import Base
from sqlalchemy import func


class PriceHistory(Base):
    __tablename__ = "price_history"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    variant_id = Column(Integer, ForeignKey("product_variants.id"), nullable=True)
    old_price = Column(Float)
    new_price = Column(Float)
    currency = Column(String(10))
    country = Column(String(100))
    changed_at = Column(DateTime(timezone=True), server_default=func.now())
