from fastapi import APIRouter
from app.schemas.request import RequestConfig
from app.services.http_client import send_request


#creates router which allows us to connect to main FastApi app
router = APIRouter()

#Demo model
@router.post("/requests/") 
async def create_request(config: RequestConfig):
    response = await send_request(config)

    








