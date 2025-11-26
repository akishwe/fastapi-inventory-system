from sqlalchemy import Column, Integer, ForeignKey
from app.core.database import Base


class ReorderRule(Base):
    __tablename__ = "reorder_rule"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("product.id"))
    warehouse_id = Column(Integer, ForeignKey("warehouse.id"))
    min_qty = Column(Integer, nullable=False)
    max_qty = Column(Integer, nullable=False)