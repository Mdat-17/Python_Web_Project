from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.item_service import ItemService

router = APIRouter(prefix="/api/items", tags=["Items"])


@router.get("/")
def get_items(db: Session = Depends(get_db)):
    service = ItemService(db)
    return service.get_items()
