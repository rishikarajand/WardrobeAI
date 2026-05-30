from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.wardrobe_model import WardrobeItem
from app.schemas.wardrobe_schema import (
    WardrobeItemCreate,
    WardrobeItemResponse
)

router = APIRouter(
    prefix="/api/wardrobe",
    tags=["Wardrobe"]
)

# POST /api/wardrobe/ - Create a new wardrobe item
@router.post(
    "/",
    response_model=WardrobeItemResponse,
    status_code=201
)
def create_wardrobe_item(
    item: WardrobeItemCreate,
    db: Session = Depends(get_db)
):
    new_item = WardrobeItem(
        name=item.name,
        category=item.category,
        image_url=item.image_url
    )

    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return new_item