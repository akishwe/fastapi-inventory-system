from sqlalchemy import Column, Integer, String
from app.core.database import Base


class Carrier(Base):
    __tablename__ = "carrier"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(120), nullable=False)
    service_level = Column(String(120))
    contact_number = Column(String(50))
    tracking_url = Column(String(255))