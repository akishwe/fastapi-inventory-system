from sqlalchemy import Column, Integer, String, ForeignKey
from app.core.database import Base
from sqlalchemy import func
from sqlalchemy.types import DateTime


class ProductBarcode(Base):
    __tablename__ = "product_barcodes"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    variant_id = Column(Integer, ForeignKey("product_variants.id"), nullable=True)
    barcode = Column(String(100), unique=True)
    type = Column(String(50), default="EAN")  # EAN, UPC, QR, etc.
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())