import datetime
from sqlalchemy import Column, String, Integer, DateTime
from sqlalchemy.orm import relationship
from app.core.database import Base

class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(Integer, primary_key=True)
    customer_name = Column(String(150))
    email = Column(String(150))
    phone = Column(String(50))
    gst_number = Column(String(50), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    addresses = relationship("Address", back_populates="customer", lazy="dynamic")
    contacts = relationship("Contact", back_populates="customer", lazy="dynamic")
    sales_orders = relationship("SalesOrder", back_populates="customer")