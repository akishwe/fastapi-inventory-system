from sqlalchemy import Column, Integer, Numeric, String
from app.core.database import Base


class RegionalTax(Base):
    __tablename__ = "regional_tax"

    id = Column(Integer, primary_key=True, index=True)
    country = Column(String(80), nullable=False)
    state = Column(String(80))
    tax_rate = Column(Numeric(5, 2), nullable=False)
    description = Column(String(255))
    effective_date = Column(String(10), nullable=False)
    expiration_date = Column(String(10))
    created_by = Column(String(100))
    updated_by = Column(String(100))
    is_active = Column(Integer, default=1)  # 1 for active, 0 for inactive
    