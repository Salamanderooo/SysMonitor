#Sends requests and receives answers
#basically browser without browser  
import httpx2
from app.schemas.request import RequestConfig

client = httpx2.AsyncClient()

async def send_request(config: RequestConfig):
    r = await client.request(
        method = config.method,
        url= config.url,
        params= config.params,
        headers= config.headers,
        json= config.body,
        timeout= config.timeout
     )
    return r
    
    