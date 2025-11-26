from sqlalchemy import Column, Integer, String, ForeignKey
from app.core.database import Base


class BinLocation(Base):
    __tablename__ = "bin_location"

    id = Column(Integer, primary_key=True, index=True)
    warehouse_id = Column(Integer, ForeignKey("warehouse.id"))
    code = Column(String(50), nullable=False)
    description = Column(String(255))
    