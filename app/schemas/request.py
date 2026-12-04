from pydantic import BaseModel
from typing import Literal
class RequestConfig(BaseModel):
    method: Literal["GET", "POST", "PUT", "DELETE"]
    url: str
    params: dict = {}
    headers: dict | None = None
    timeout:float = 10.0