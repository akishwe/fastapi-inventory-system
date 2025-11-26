from sqlalchemy import Column, Integer, ForeignKey
from app.core.database import Base


class ShipmentItem(Base):
    __tablename__ = "shipment_item"

    id = Column(Integer, primary_key=True, index=True)
    shipment_id = Column(Integer, ForeignKey("shipment.id"), nullable=False)
    sales_order_item_id = Column(Integer, ForeignKey("sales_order_item.id"), nullable=False)
    quantity = Column(Integer, nullable=False)