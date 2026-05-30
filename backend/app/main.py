from fastapi import FastAPI

from app.database import engine
from app.models.wardrobe_model import WardrobeItem
from app.database import Base
from app.routers import wardrobe_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(wardrobe_router.router)
@app.get("/")
def root():
    return {"message": "WardrobeAI API is running"}
