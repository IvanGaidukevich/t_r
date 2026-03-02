from db import Base, engine, SessionLocal
from model import ShoppingItem
from crud import create_shopping_item, get_all_shopping_items, update_shopping_item_purchased, delete_shopping_item

db = SessionLocal()

def init_db():
    Base.metadata.create_all(engine)

init_db()


# item = create_shopping_item(db, "Tea", 100)

# update_shopping_item_purchased(db, 1)

delete_shopping_item(db, 2)

items = get_all_shopping_items(db)

print("----------------------------------------------------")
for item in items:
    print(item)
    print("----------------------------------------------------")