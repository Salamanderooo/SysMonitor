from pydantic import BaseModel, Field, HttpUrl
from typing import Literal, Any

#Configuration Model for reponse_handler
#Sets validations and requirements, used directly in requirements

class ResponseConfig(BaseModel):
    method: Literal["GET", "POST", "PUT", "DELETE"]
    url: HttpUrl
    status_code: int | None = None
    body: Any | None = None
    headers: dict 
    elapsed_time: float  
    
    