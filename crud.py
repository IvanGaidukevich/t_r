from model import ShoppingItem
from sqlalchemy.orm import Session


def create_shopping_item(session: Session, name: str, quantity: int = 1):
    shopping_item = ShoppingItem(
        name=name,
        quantity=quantity,
    )
    session.add(shopping_item)
    session.commit()
    session.refresh(shopping_item)
    return shopping_item


def get_all_shopping_items(session: Session):
    return (session.query(ShoppingItem)
            .filter(ShoppingItem.purchased)
            .order_by(ShoppingItem.quantity.desc())
            .all())


def update_shopping_item_purchased(session: Session, item_id: int):
    shopping_item = session.query(ShoppingItem).get(item_id)
    if shopping_item:
        shopping_item.purchased = True
        session.commit()
        session.refresh(shopping_item)

def delete_shopping_item(session: Session, item_id: int):
    shopping_item = session.query(ShoppingItem).get(item_id)
    if shopping_item:
        session.delete(shopping_item)
        session.commit()
        session.refresh(shopping_item)

