from pydantic import BaseModel

# this defines what the frontend must send.
class WardrobeItemCreate(BaseModel):
    name: str
    category: str
    image_url: str

# this is defines what the fastapi will return 
class WardrobeItemResponse(BaseModel):
    id: int
    name: str
    category: str
    image_url: str

    class Config:
        from_attributes = True