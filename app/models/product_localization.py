from sqlalchemy import Column, Integer, String, ForeignKey
from app.core.database import Base
from sqlalchemy import func
from sqlalchemy.types import DateTime


class ProductLocalization(Base):
    __tablename__ = "product_localizations"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    language_code = Column(String(10), nullable=False)
    name = Column(String(255))
    description = Column(String(1024))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())