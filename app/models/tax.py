from sqlalchemy import Column, Integer, String, Float, DateTime
from app.core.database import Base
from sqlalchemy import func

class Tax(Base):
    __tablename__ = "taxes"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    country = Column(String(100))
    rate_percent = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())