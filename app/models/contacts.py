from sqlalchemy import Column, Integer, String, Enum, Boolean
from sqlalchemy.orm import relationship
from app.core.database import Base
from enum import Enum as EntityType
class Contact(Base):
    __tablename__ = "contacts"

    contact_id = Column(Integer, primary_key=True)
    entity_type = Column(Enum(EntityType))
    entity_id = Column(Integer)
    name = Column(String(150))
    email = Column(String(150))
    phone = Column(String(50))
    designation = Column(String(100))
    is_primary = Column(Boolean, default=False)

    customer = relationship("Customer", primaryjoin="and_(Contact.entity_id==Customer.customer_id, "
                                                    "Contact.entity_type=='customer')", viewonly=True)

    supplier = relationship("Supplier", primaryjoin="and_(Contact.entity_id==Supplier.supplier_id, "
                                                    "Contact.entity_type=='supplier')", viewonly=True)