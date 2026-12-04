from fastapi import APIRouter
from pydantic import BaseModel


#Demo model
class Item(BaseModel):
    name: str
    description: str | None = None


router = APIRouter()

@router.post("/requests/")
def create_item(item: Item):
    return {"message": "Item created"}

@router

