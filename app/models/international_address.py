from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from app.core.database import Base
from sqlalchemy import func


class InternationalAddress(Base):
    __tablename__ = "international_addresses"
    id = Column(Integer, primary_key=True, index=True)
    entity_type = Column(String(50))  # 'customer' or 'supplier' or 'warehouse'
    entity_id = Column(Integer)
    address_line1 = Column(String(255))
    address_line2 = Column(String(255), nullable=True)
    city = Column(String(100))
    state = Column(String(100))
    country = Column(String(100))
    postal_code = Column(String(20))
    phone = Column(String(50), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())