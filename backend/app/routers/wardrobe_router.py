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

# POST /api/wardrobe/ - Create a new wardrobe item ✅
@router.post(
    "/",
    response_model=WardrobeItemResponse,
    status_code=201
)
def create_wardrobe_item(item: WardrobeItemCreate, db: Session = Depends(get_db)):
    new_item = WardrobeItem(
        name=item.name,
        category=item.category,
        image_url=item.image_url
    )

    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return new_item

from fastapi import HTTPException

# GET /api/wardrobe/{item_id} - Get a wardrobe item by ID ✅
@router.get(
    "/{item_id}",
    response_model=WardrobeItemResponse
)
def get_wardrobe_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(WardrobeItem).filter(WardrobeItem.id == item_id ).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Wardrobe item not found"
        )

    return item

# DELETE /api/wardrobe/{item_id} - Delete a wardrobe item ✅
@router.delete(
    "/{item_id}",
    status_code=204
)
def delete_wardrobe_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(WardrobeItem).filter(WardrobeItem.id == item_id ).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Wardrobe item not found"
        )

    db.delete(item)
    db.commit()

from fastapi import HTTPException

# PUT /api/wardrobe/{item_id} - Update a wardrobe item ✅
@router.put(
    "/{item_id}",
    response_model=WardrobeItemResponse
)
def update_wardrobe_item(
    item_id: int,
    updated_item: WardrobeItemCreate,
    db: Session = Depends(get_db)
):
    item = db.query(WardrobeItem).filter(
        WardrobeItem.id == item_id
    ).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Wardrobe item not found"
        )

    item.name = updated_item.name
    item.category = updated_item.category
    item.image_url = updated_item.image_url

    db.commit()
    db.refresh(item)

    return item