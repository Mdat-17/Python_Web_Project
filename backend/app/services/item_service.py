from sqlalchemy.orm import Session

from app.repositories.item_repo import ItemRepository


class ItemService:
    def __init__(self, db: Session):
        self.repo = ItemRepository(db)

    def get_items(self):
        return self.repo.get_all()
