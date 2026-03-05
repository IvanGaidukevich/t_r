from db import Base, engine, SessionLocal
from model import ShoppingItem
import crud
db = SessionLocal()

def init_db():
    Base.metadata.create_all(engine)

init_db()


# item = create_shopping_item(db, "Tea", 100)

# update_shopping_item_purchased(db, 1)

# delete_shopping_item(db, 2)

# items = crud.search_shopping_items_eq_name(db, "Milk")
# items = crud.search_shopping_items_part_name(db, "Milk")
items = crud.filter_quantity_shopping_items(db, 2, 100000000, reverse=False)

print("----------------------------------------------------")
for item in items:
    print(item)
    print("----------------------------------------------------")