from sqlalchemy.orm import Session

from app.models.item_model import Item


class ItemRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Item).all()
