import datetime

from sqlalchemy import Column, Integer, String, Boolean, DateTime
from db import Base


class ShoppingItem(Base):
    __tablename__ = 'shopping_items'

    id = Column(Integer, primary_key=True)
    name = Column(String(64), nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    purchased = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, nullable=False, default=datetime.datetime.now())

    def __repr__(self):
        return f'{self.id} | {self.name} | {self.quantity} | {self.purchased} | {self.created_at}>'

