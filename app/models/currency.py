from sqlalchemy import Column, Integer, String, Float, DateTime
from app.core.database import Base
from sqlalchemy import func


class Currency(Base):
    __tablename__ = "currencies"
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(10), unique=True)
    name = Column(String(100))
    exchange_rate_to_usd = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
