from pydantic import BaseModel, Field, HttpUrl
from typing import Literal
class RequestConfig(BaseModel):
    method: Literal["GET", "POST", "PUT", "DELETE"]
    url: HttpUrl
    params: dict = Field(default_factory=dict)
    body: dict | None = None
    headers: dict | None = None
    timeout:float = Field(default=10.0, ge=1, le=1000) 
    

