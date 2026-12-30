from fastapi import APIRouter
from app.schemas.request import RequestConfig
from app.services.http_client import send_request
from app.services.response_handler import view_response



#creates router which allows us to connect to main FastApi app
router = APIRouter()

#Demo model
@router.post("/requests/") 
async def create_request(config: RequestConfig):
    response, elapsed = await send_request(config)

    response_config = view_response(response, elapsed)

    return response_config









